"""Independent NLP-based slop analyzer for SlopShield Stage 3.

This module is intentionally *separate* from the AI-authorship detector
(ml/predict.py). It uses lightweight, rule-based linguistic signals to assess
writing quality — repetition, generic/filler phrasing, structural uniformity,
vocabulary diversity and low-information content — and produces an explainable
Slop Score (0-100) with per-indicator breakdowns and improvement suggestions.

Design principles:
  * No ML model is trained or loaded here — pure deterministic NLP.
  * AI-generated text is NOT treated as automatically low quality. The slop
    score reflects writing signals only, independent of authorship.
  * Every score is derived from the input text; nothing is fabricated.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import List, Sequence

import numpy as np

# ---------------------------------------------------------------------------
# Lexicons
# ---------------------------------------------------------------------------

GENERIC_PHRASES: Sequence[str] = (
    "in conclusion",
    "it is important to note",
    "it is crucial to note",
    "furthermore",
    "moreover",
    "in addition",
    "additionally",
    "in today's society",
    "in today's world",
    "in the modern world",
    "in the current era",
    "in recent years",
    "in the age of",
    "a testament to",
    "plays a vital role",
    "plays a crucial role",
    "serves as a reminder",
    "stands as a",
    "not only but also",
    "on the one hand",
    "on the other hand",
    "needless to say",
    "goes without saying",
    "it goes without saying",
    "last but not least",
    "all in all",
    "at the end of the day",
    "when it comes to",
    "when it comes down to",
    "as a matter of fact",
    "in point of fact",
    "the fact that",
    "due to the fact that",
    "regarding",
    "with regards to",
    "in order to",
    "so as to",
    "has the potential to",
    "has the ability to",
    "is able to",
    "is capable of",
    "make use of",
    "take advantage of",
    "in light of the fact",
    "for the purpose of",
    "with the aim of",
    "it is worth mentioning",
    "it should be noted",
    "it is worth noting",
    "it is interesting to note",
)

FILLER_TOKENS: Sequence[str] = (
    "very", "really", "quite", "rather", "pretty", "somewhat", "fairly",
    "extremely", "incredibly", "absolutely", "totally", "completely",
    "utterly", "basically", "essentially", "literally", "actually",
    "generally", "typically", "usually", "often", "probably", "possibly",
    "perhaps", "maybe", "just", "simply", "merely", "only", "even",
    "still", "also", "then", "now", "today", "currently",
)

STOPWORDS: Sequence[str] = (
    "the", "a", "an", "and", "or", "but", "if", "then", "else", "when",
    "at", "from", "by", "for", "with", "about", "against", "between",
    "into", "through", "during", "before", "after", "above", "below",
    "to", "of", "in", "on", "out", "over", "under", "again", "further",
    "once", "here", "there", "when", "where", "why", "how", "all", "any",
    "both", "each", "few", "more", "most", "other", "some", "such", "no",
    "nor", "not", "only", "own", "same", "so", "than", "too", "can", "will",
    "just", "should", "now", "is", "are", "was", "were", "be", "been",
    "being", "have", "has", "had", "having", "do", "does", "did", "doing",
    "i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you",
    "your", "yours", "yourself", "yourselves", "he", "him", "his", "himself",
    "she", "her", "hers", "herself", "it", "its", "itself", "they", "them",
    "their", "theirs", "themselves", "what", "which", "who", "whom", "this",
    "that", "these", "those", "am",
)

def _tokenize(text: str) -> List[str]:
    """Lowercase word-tokenise using word boundaries."""
    return re.findall(r"[A-Za-z0-9']+", text.lower())


def _split_sentences(text: str) -> List[str]:
    """Naïve sentence splitter on . ! ? keeping boundaries."""
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"\'\(])", text.strip())
    sentences: List[str] = []
    for part in parts:
        for sub in part.split("\n"):
            sub = sub.strip()
            if sub:
                sentences.append(sub)
    if not sentences and text.strip():
        sentences = [text.strip()]
    return sentences


def _ngrams(tokens: Sequence[str], n: int) -> List[str]:
    return [" ".join(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]


def _clamp(value: float, lo: float = 0.0, hi: float = 100.0) -> float:
    return max(lo, min(hi, float(value)))
def _repetition_score(text: str, tokens: List[str]) -> float:
    """Repetitive phrasing (0-100, higher = more repetitive).

    Signals:
      * bigram/trigram repeat rate (share of n-grams that appear >1 time)
      * repeated sentence-starter phrases
    """
    if len(tokens) < 4:
        return 0.0

    bigrams = _ngrams(tokens, 2)
    trigrams = _ngrams(tokens, 3)

    def repeat_rate(ngrams: List[str]) -> float:
        if not ngrams:
            return 0.0
        counts = {}
        for g in ngrams:
            counts[g] = counts.get(g, 0) + 1
        repeated = sum(1 for c in counts.values() if c > 1)
        return repeated / len(counts)

    bigram_repeat = repeat_rate(bigrams)
    trigram_repeat = repeat_rate(trigrams)

    sentences = _split_sentences(text)
    starters = []
    for s in sentences:
        toks = _tokenize(s)
        if len(toks) >= 2:
            starters.append(" ".join(toks[:2]))
    starter_repeat = 0.0
    if starters:
        counts = {}
        for st in starters:
            counts[st] = counts.get(st, 0) + 1
        repeated = sum(1 for c in counts.values() if c > 1)
        starter_repeat = repeated / len(counts)

    score = 0.5 * bigram_repeat + 0.3 * trigram_repeat + 0.2 * starter_repeat
    return _clamp(score * 100.0)


def _generic_phrase_score(text: str) -> float:
    """Generic filler-phrase density (0-100, higher = more generic)."""
    lowered = text.lower()
    total_words = max(len(_tokenize(text)), 1)
    matches = sum(1 for phrase in GENERIC_PHRASES if phrase in lowered)
    density = matches / total_words
    return _clamp(density * 400.0)


def _filler_score(text: str, tokens: List[str]) -> float:
    """Filler / hedge / intensifier density (0-100, higher = more filler)."""
    if not tokens:
        return 0.0
    filler_set = set(FILLER_TOKENS)
    filler_count = sum(1 for t in tokens if t in filler_set)
    density = filler_count / len(tokens)
    return _clamp(density * 250.0)


def _vocab_diversity_score(tokens: List[str]) -> float:
    """Vocabulary diversity (0-100, higher = *less* diverse = more slop)."""
    if len(tokens) < 10:
        return 0.0
    unique = len(set(tokens))
    ttr = unique / len(tokens)
    score = (0.75 - ttr) / 0.75
    return _clamp(score * 100.0)


def _sentence_variation_score(text: str, sentences: List[str]) -> float:
    """Structural uniformity (0-100, higher = more uniform = more slop)."""
    if len(sentences) < 2:
        return 0.0
    lengths = [len(_tokenize(s)) for s in sentences if _tokenize(s)]
    if len(lengths) < 2:
        return 0.0
    mean = float(np.mean(lengths))
    if mean == 0:
        return 0.0
    std = float(np.std(lengths))
    cv = std / mean
    score = 1.0 - min(cv / 0.8, 1.0)
    return _clamp(score * 100.0)


def _low_information_score(tokens: List[str]) -> float:
    """Low-information writing (0-100, higher = more low-info)."""
    if not tokens:
        return 0.0
    stop_set = set(STOPWORDS)
    stop_count = sum(1 for t in tokens if t in stop_set)
    return _clamp((stop_count / len(tokens)) * 120.0)

def _sentence_insights(text: str, sentences: List[str], tokens: List[str]) -> List[dict]:
    """Flag individual sentences that contribute to slop signals."""
    insights: List[dict] = []
    lowered = text.lower()
    for idx, s in enumerate(sentences):
        stoks = _tokenize(s)
        if not stoks:
            continue
        reasons: List[str] = []
        s_low = s.lower()

        for phrase in GENERIC_PHRASES:
            if phrase in s_low:
                reasons.append(f"generic phrase: “{phrase}”")
                break

        if len(stoks) >= 2:
            starter = " ".join(stoks[:2])
            starter_count = sum(
                1 for other in sentences
                if _tokenize(other)[:2] == starter.split()
            )
            if starter_count > 1:
                reasons.append(f"repeated opener: “{starter}”")

        if len(stoks) > 40:
            reasons.append("unusually long sentence")

        if reasons:
            insights.append({
                "index": idx,
                "text": s.strip(),
                "words": len(stoks),
                "reasons": reasons,
            })
    return insights


@dataclass
class SlopIndicator:
    name: str
    score: float
    level: str
    detail: str
    suggestion: str


@dataclass
class SlopAnalysisResult:
    text: str
    overall_score: float
    indicators: List[SlopIndicator] = field(default_factory=list)
    sentence_insights: List[dict] = field(default_factory=list)
    stats: dict = field(default_factory=dict)
    suggestions: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "overall_score": round(self.overall_score, 1),
            "indicators": [
                {
                    "name": i.name,
                    "score": round(i.score, 1),
                    "level": i.level,
                    "detail": i.detail,
                    "suggestion": i.suggestion,
                }
                for i in self.indicators
            ],
            "sentence_insights": self.sentence_insights,
            "stats": self.stats,
            "suggestions": self.suggestions,
        }

def score_to_level(score: float) -> str:
    if score < 30:
        return "Low"
    if score < 60:
        return "Moderate"
    return "High"


def _indicator_detail(name: str, score: float) -> str:
    level = score_to_level(score)
    details = {
        "Repetitive Phrasing": (
            f"{level} repetition ({score:.0f}/100). Repeated bigrams/trigrams "
            "or sentence openers make writing feel formulaic."
        ),
        "Generic Filler Density": (
            f"{level} generic-phrase density ({score:.0f}/100). Formulaic "
            "transitions and filler expressions dilute substance."
        ),
        "Structural Uniformity": (
            f"{level} sentence-length uniformity ({score:.0f}/100). Evenly "
            "sized sentences create a flat, mechanical rhythm."
        ),
        "Voice Originality": (
            f"{level} vocabulary diversity ({score:.0f}/100). Low lexical "
            "variety and high stopword share suggest thin substance."
        ),
    }
    return details.get(name, f"{level} ({score:.0f}/100).")


def _indicator_suggestion(name: str, score: float) -> str:
    if score < 30:
        return ""
    suggestions = {
        "Repetitive Phrasing": (
            "Vary sentence openings and rephrase repeated word pairs."
        ),
        "Generic Filler Density": (
            "Replace boilerplate transitions with specific, concrete phrasing."
        ),
        "Structural Uniformity": (
            "Mix short and long sentences to create natural rhythm."
        ),
        "Voice Originality": (
            "Choose more precise, varied vocabulary and cut filler words."
        ),
    }
    return suggestions.get(name, "")


def analyze_slop(text: str) -> SlopAnalysisResult:
    """Analyze text for slop signals and return an explainable result."""
    tokens = _tokenize(text)
    sentences = _split_sentences(text)
    word_count = len(tokens)
    sentence_count = max(len(sentences), 1)

    repetition = _repetition_score(text, tokens)
    generic = _generic_phrase_score(text)
    filler = _filler_score(text, tokens)
    diversity = _vocab_diversity_score(tokens)
    uniformity = _sentence_variation_score(text, sentences)
    low_info = _low_information_score(tokens)

    voice_originality = _clamp(0.6 * diversity + 0.4 * low_info)

    indicators = [
        SlopIndicator(
            name="Repetitive Phrasing",
            score=repetition,
            level=score_to_level(repetition),
            detail=_indicator_detail("Repetitive Phrasing", repetition),
            suggestion=_indicator_suggestion("Repetitive Phrasing", repetition),
        ),
        SlopIndicator(
            name="Generic Filler Density",
            score=generic,
            level=score_to_level(generic),
            detail=_indicator_detail("Generic Filler Density", generic),
            suggestion=_indicator_suggestion("Generic Filler Density", generic),
        ),
        SlopIndicator(
            name="Structural Uniformity",
            score=uniformity,
            level=score_to_level(uniformity),
            detail=_indicator_detail("Structural Uniformity", uniformity),
            suggestion=_indicator_suggestion("Structural Uniformity", uniformity),
        ),
        SlopIndicator(
            name="Voice Originality",
            score=voice_originality,
            level=score_to_level(voice_originality),
            detail=_indicator_detail("Voice Originality", voice_originality),
            suggestion=_indicator_suggestion("Voice Originality", voice_originality),
        ),
    ]

    weights = {
        "Repetitive Phrasing": 0.25,
        "Generic Filler Density": 0.25,
        "Structural Uniformity": 0.20,
        "Voice Originality": 0.30,
    }
    overall = sum(
        ind.score * weights[ind.name] for ind in indicators
    )
    overall = _clamp(overall)

    sentence_insights = _sentence_insights(text, sentences, tokens)

    suggestions = [ind.suggestion for ind in indicators if ind.suggestion]
    seen = set()
    suggestions = [s for s in suggestions if not (s in seen or seen.add(s))]

    unique = len(set(tokens))
    ttr = unique / word_count if word_count else 0.0
    avg_sentence_len = word_count / sentence_count if sentence_count else 0.0
    stop_set = set(STOPWORDS)
    stop_share = sum(1 for t in tokens if t in stop_set) / word_count if word_count else 0.0
    stats = {
        "words": word_count,
        "characters": len(text),
        "sentences": sentence_count,
        "avg_sentence_length": round(avg_sentence_len, 1),
        "vocab_diversity_ttr": round(ttr, 3),
        "stopword_share": round(stop_share, 3),
        "filler_token_count": sum(1 for t in tokens if t in set(FILLER_TOKENS)),
    }

    return SlopAnalysisResult(
        text=text,
        overall_score=round(overall, 1),
        indicators=indicators,
        sentence_insights=sentence_insights,
        stats=stats,
        suggestions=suggestions,
    )

