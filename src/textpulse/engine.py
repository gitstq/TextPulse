"""
TextPulse - Lightweight Text Intelligence Engine
轻量级文本智能摘要与关键词提取引擎

A zero-dependency, pure Python text intelligence engine that provides
extractive summarization, keyword extraction, readability scoring,
sentiment analysis, text statistics, and batch processing capabilities.
"""

import argparse
import json
import os
import re
import sys
import math
import html
from collections import Counter, defaultdict
from typing import List, Dict, Tuple, Optional, Any


# ============================================================
# Text Preprocessor
# ============================================================

class TextPreprocessor:
    """Text preprocessing and normalization engine."""

    # Common English stop words
    EN_STOP_WORDS = frozenset({
        'a', 'an', 'the', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'is', 'are', 'was', 'were', 'be', 'been',
        'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
        'could', 'should', 'may', 'might', 'shall', 'can', 'need', 'dare',
        'ought', 'used', 'it', 'its', 'this', 'that', 'these', 'those',
        'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you',
        'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his',
        'himself', 'she', 'her', 'hers', 'herself', 'itself', 'they', 'them',
        'their', 'theirs', 'themselves', 'what', 'which', 'who', 'whom',
        'when', 'where', 'why', 'how', 'all', 'each', 'every', 'both', 'few',
        'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only',
        'own', 'same', 'so', 'than', 'too', 'very', 'just', 'because', 'as',
        'until', 'while', 'about', 'between', 'through', 'during', 'before',
        'after', 'above', 'below', 'up', 'down', 'out', 'off', 'over', 'under',
        'again', 'further', 'then', 'once', 'here', 'there', 'if', 'also',
        'into', 'am', 'any', 'get', 'got', 'much', 'many', 'well', 'back',
        'even', 'still', 'way', 'take', 'come', 'make', 'like', 'long',
        'look', 'day', 'find', 'give', 'tell', 'new', 'now', 'one', 'two',
        'see', 'know', 'say', 'said', 'use', 'her', 'than', 'then', 'them',
        'well', 'went', 'made', 'really', 'right', 'thing', 'things', 'think',
        'good', 'great', 'first', 'time', 'way', 'work', 'year', 'people',
    })

    # Common Chinese stop words
    ZH_STOP_WORDS = frozenset({
        '的', '了', '在', '是', '我', '有', '和', '就', '不', '人', '都', '一',
        '一个', '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有',
        '看', '好', '自己', '这', '他', '她', '它', '们', '那', '里', '又', '把',
        '让', '给', '从', '而', '对', '与', '但', '被', '吗', '呢', '吧', '啊',
        '哦', '嗯', '呀', '么', '哈', '嘛', '啦', '呗', '可以', '能', '这个',
        '那个', '什么', '怎么', '为什么', '哪', '谁', '多', '少', '几', '还',
        '已', '已经', '过', '来', '去', '得', '地', '着', '等', '等等', '以',
        '及', '或', '或者', '如果', '因为', '所以', '但是', '不过', '然而',
        '虽然', '尽管', '因此', '于是', '然后', '接着', '最后', '首先', '其次',
        '其', '其中', '之', '于', '中', '为', '所', '以', '可', '将', '会',
        '该', '此', '这些', '那些', '每', '各', '某', '任何', '所有', '有些',
        '无', '没', '非', '未', '别', '另', '其他', '另外', '此外', '同时',
        '并且', '而且', '不仅', '只', '只是', '才', '更', '最', '太', '非常',
        '比较', '相当', '十分', '挺', '真', '正', '在', '向', '往', '从',
        '自', '由', '到', '至', '当', '时', '时候', '后', '前', '间',
    })

    # Sentence-ending punctuation
    SENTENCE_ENDINGS = re.compile(r'[.!?。！？\n]+')
    # Word tokenizer for English
    WORD_PATTERN = re.compile(r"[a-zA-Z]+(?:'[a-zA-Z]+)?")
    # Chinese character pattern
    ZH_CHAR_PATTERN = re.compile(r'[\u4e00-\u9fff]+')
    # HTML tag pattern
    HTML_TAG_PATTERN = re.compile(r'<[^>]+>')
    # Whitespace normalization
    WHITESPACE_PATTERN = re.compile(r'\s+')

    @classmethod
    def clean_text(cls, text: str) -> str:
        """Remove HTML tags, normalize whitespace, and strip leading/trailing spaces."""
        text = html.unescape(text)
        text = cls.HTML_TAG_PATTERN.sub(' ', text)
        text = cls.WHITESPACE_PATTERN.sub(' ', text)
        return text.strip()

    @classmethod
    def split_sentences(cls, text: str) -> List[str]:
        """Split text into sentences, handling both English and Chinese punctuation."""
        text = cls.clean_text(text)
        # Split on sentence endings
        parts = cls.SENTENCE_ENDINGS.split(text)
        sentences = []
        for part in parts:
            stripped = part.strip()
            if stripped and len(stripped) > 3:
                sentences.append(stripped)
        return sentences

    @classmethod
    def tokenize(cls, text: str) -> List[str]:
        """Tokenize text into words, supporting both English and Chinese."""
        tokens = []
        # Extract English words
        en_words = cls.WORD_PATTERN.findall(text.lower())
        tokens.extend(w for w in en_words if len(w) > 1)
        # Extract Chinese characters (as individual chars or bigrams)
        zh_matches = cls.ZH_CHAR_PATTERN.findall(text)
        for match in zh_matches:
            if len(match) == 1:
                tokens.append(match)
            else:
                # Use bigrams for Chinese
                for i in range(len(match) - 1):
                    tokens.append(match[i:i + 2])
                # Also add single chars for short matches
                if len(match) <= 4:
                    for ch in match:
                        tokens.append(ch)
        return tokens

    @classmethod
    def tokenize_words(cls, text: str) -> List[str]:
        """Tokenize into individual words (no bigrams for Chinese)."""
        tokens = []
        en_words = cls.WORD_PATTERN.findall(text.lower())
        tokens.extend(w for w in en_words if len(w) > 1)
        zh_chars = cls.ZH_CHAR_PATTERN.findall(text)
        for match in zh_chars:
            for ch in match:
                tokens.append(ch)
        return tokens

    @classmethod
    def is_stop_word(cls, word: str) -> bool:
        """Check if a word is a stop word (English or Chinese)."""
        return word.lower() in cls.EN_STOP_WORDS or word in cls.ZH_STOP_WORDS

    @classmethod
    def remove_stop_words(cls, tokens: List[str]) -> List[str]:
        """Remove stop words from token list."""
        return [t for t in tokens if not cls.is_stop_word(t)]

    @classmethod
    def detect_language(cls, text: str) -> str:
        """Detect if text is primarily Chinese, English, or mixed."""
        zh_count = len(cls.ZH_CHAR_PATTERN.findall(text))
        en_count = len(cls.WORD_PATTERN.findall(text))
        total = zh_count + en_count
        if total == 0:
            return 'unknown'
        zh_ratio = zh_count / total
        if zh_ratio > 0.7:
            return 'zh'
        elif zh_ratio < 0.3:
            return 'en'
        else:
            return 'mixed'


# ============================================================
# Text Statistics
# ============================================================

class TextStats:
    """Comprehensive text statistics calculator."""

    @staticmethod
    def character_count(text: str, include_spaces: bool = True) -> int:
        """Count characters in text."""
        if include_spaces:
            return len(text)
        return len(text.replace(' ', '').replace('\n', '').replace('\t', ''))

    @staticmethod
    def word_count(text: str) -> int:
        """Count words in text (supports English and Chinese)."""
        en_words = TextPreprocessor.WORD_PATTERN.findall(text)
        zh_chars = TextPreprocessor.ZH_CHAR_PATTERN.findall(text)
        zh_word_count = sum(len(m) for m in zh_chars)
        return len(en_words) + zh_word_count

    @staticmethod
    def sentence_count(text: str) -> int:
        """Count sentences in text."""
        return len(TextPreprocessor.split_sentences(text))

    @staticmethod
    def paragraph_count(text: str) -> int:
        """Count paragraphs in text."""
        paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
        return max(len(paragraphs), 1)

    @staticmethod
    def avg_word_length(text: str) -> float:
        """Calculate average word length."""
        words = TextPreprocessor.WORD_PATTERN.findall(text)
        if not words:
            return 0.0
        return sum(len(w) for w in words) / len(words)

    @staticmethod
    def avg_sentence_length(text: str) -> float:
        """Calculate average sentence length in words."""
        sentences = TextPreprocessor.split_sentences(text)
        if not sentences:
            return 0.0
        total_words = sum(TextStats.word_count(s) for s in sentences)
        return total_words / len(sentences)

    @staticmethod
    def lexical_diversity(text: str) -> float:
        """Calculate lexical diversity (unique words / total words)."""
        tokens = TextPreprocessor.tokenize_words(text.lower())
        if not tokens:
            return 0.0
        return len(set(tokens)) / len(tokens)

    @staticmethod
    def reading_time_minutes(text: str, wpm: int = 200) -> float:
        """Estimate reading time in minutes."""
        words = TextStats.word_count(text)
        return max(words / wpm, 0.1)

    @classmethod
    def full_stats(cls, text: str) -> Dict[str, Any]:
        """Get comprehensive text statistics."""
        lang = TextPreprocessor.detect_language(text)
        return {
            'language': lang,
            'characters': cls.character_count(text),
            'characters_no_spaces': cls.character_count(text, include_spaces=False),
            'words': cls.word_count(text),
            'sentences': cls.sentence_count(text),
            'paragraphs': cls.paragraph_count(text),
            'avg_word_length': round(cls.avg_word_length(text), 2),
            'avg_sentence_length': round(cls.avg_sentence_length(text), 2),
            'lexical_diversity': round(cls.lexical_diversity(text), 4),
            'reading_time_minutes': round(cls.reading_time_minutes(text), 1),
        }


# ============================================================
# TF-IDF Engine
# ============================================================

class TFIDFEngine:
    """TF-IDF calculation engine for keyword extraction."""

    @staticmethod
    def term_frequency(tokens: List[str]) -> Counter:
        """Calculate term frequency."""
        return Counter(tokens)

    @staticmethod
    def inverse_document_frequency(
        documents: List[List[str]], smooth: bool = True
    ) -> Dict[str, float]:
        """Calculate inverse document frequency across documents."""
        n_docs = len(documents)
        if n_docs == 0:
            return {}
        doc_freq = Counter()
        for doc_tokens in documents:
            unique_tokens = set(doc_tokens)
            for token in unique_tokens:
                doc_freq[token] += 1
        idf = {}
        for term, df in doc_freq.items():
            if smooth:
                idf[term] = math.log((n_docs + 1) / (df + 1)) + 1
            else:
                idf[term] = math.log(n_docs / df) + 1
        return idf

    @classmethod
    def tfidf(
        cls, tokens: List[str], idf: Dict[str, float]
    ) -> Dict[str, float]:
        """Calculate TF-IDF scores for tokens."""
        tf = cls.term_frequency(tokens)
        max_tf = max(tf.values()) if tf else 1
        scores = {}
        for term, freq in tf.items():
            normalized_tf = 0.5 + 0.5 * (freq / max_tf)
            scores[term] = normalized_tf * idf.get(term, 1.0)
        return scores


# ============================================================
# TextRank Summarizer
# ============================================================

class TextRankSummarizer:
    """Extractive summarization using TextRank algorithm."""

    def __init__(self, damping: float = 0.85, max_iterations: int = 100,
                 convergence_threshold: float = 1e-5):
        self.damping = damping
        self.max_iterations = max_iterations
        self.convergence_threshold = convergence_threshold

    def _sentence_similarity(self, sent1: List[str], sent2: List[str]) -> float:
        """Calculate cosine similarity between two sentences."""
        if not sent1 or not sent2:
            return 0.0
        counter1 = Counter(sent1)
        counter2 = Counter(sent2)
        all_words = set(counter1.keys()) | set(counter2.keys())
        if not all_words:
            return 0.0
        dot_product = sum(counter1[w] * counter2[w] for w in all_words)
        norm1 = math.sqrt(sum(v ** 2 for v in counter1.values()))
        norm2 = math.sqrt(sum(v ** 2 for v in counter2.values()))
        if norm1 == 0 or norm2 == 0:
            return 0.0
        return dot_product / (norm1 * norm2)

    def _build_similarity_matrix(
        self, sentences_tokens: List[List[str]]
    ) -> List[List[float]]:
        """Build sentence similarity matrix."""
        n = len(sentences_tokens)
        matrix = [[0.0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                sim = self._sentence_similarity(
                    sentences_tokens[i], sentences_tokens[j]
                )
                matrix[i][j] = sim
                matrix[j][i] = sim
        return matrix

    def _pagerank(self, matrix: List[List[float]]) -> List[float]:
        """Run PageRank algorithm on similarity matrix."""
        n = len(matrix)
        if n == 0:
            return []
        if n == 1:
            return [1.0]

        scores = [1.0 / n] * n
        for _ in range(self.max_iterations):
            new_scores = [0.0] * n
            for i in range(n):
                rank_sum = 0.0
                for j in range(n):
                    if i != j:
                        out_sum = sum(matrix[j])
                        if out_sum > 0:
                            rank_sum += matrix[j][i] / out_sum * scores[j]
                new_scores[i] = (1 - self.damping) / n + self.damping * rank_sum
            # Check convergence
            diff = sum(abs(new_scores[i] - scores[i]) for i in range(n))
            scores = new_scores
            if diff < self.convergence_threshold:
                break
        return scores

    def summarize(
        self, text: str, num_sentences: int = 3, min_sentence_length: int = 10
    ) -> str:
        """Generate extractive summary of text.

        Args:
            text: Input text to summarize.
            num_sentences: Number of sentences to include in summary.
            min_sentence_length: Minimum character length for a sentence.

        Returns:
            Summary string.
        """
        sentences = TextPreprocessor.split_sentences(text)
        # Filter short sentences
        valid_sentences = [
            s for s in sentences if len(s) >= min_sentence_length
        ]
        if not valid_sentences:
            return text[:200] + '...' if len(text) > 200 else text

        # Tokenize sentences
        sentences_tokens = [
            TextPreprocessor.remove_stop_words(TextPreprocessor.tokenize(s))
            for s in valid_sentences
        ]

        # Build similarity matrix and run TextRank
        sim_matrix = self._build_similarity_matrix(sentences_tokens)
        scores = self._pagerank(sim_matrix)

        # Rank sentences by score
        ranked = sorted(
            enumerate(scores), key=lambda x: x[1], reverse=True
        )

        # Select top sentences, maintaining original order
        top_indices = sorted([idx for idx, _ in ranked[:num_sentences]])
        summary_sentences = [valid_sentences[i] for i in top_indices]

        return ' '.join(summary_sentences)

    def summarize_with_scores(
        self, text: str, num_sentences: int = 3, min_sentence_length: int = 10
    ) -> List[Dict[str, Any]]:
        """Generate summary with importance scores for each sentence.

        Returns:
            List of dicts with 'sentence' and 'score' keys.
        """
        sentences = TextPreprocessor.split_sentences(text)
        valid_sentences = [
            s for s in sentences if len(s) >= min_sentence_length
        ]
        if not valid_sentences:
            return [{'sentence': text, 'score': 1.0}]

        sentences_tokens = [
            TextPreprocessor.remove_stop_words(TextPreprocessor.tokenize(s))
            for s in valid_sentences
        ]

        sim_matrix = self._build_similarity_matrix(sentences_tokens)
        scores = self._pagerank(sim_matrix)

        ranked = sorted(
            enumerate(scores), key=lambda x: x[1], reverse=True
        )
        top_indices = sorted([idx for idx, _ in ranked[:num_sentences]])

        return [
            {
                'sentence': valid_sentences[i],
                'score': round(scores[i], 4),
                'index': i,
            }
            for i in top_indices
        ]


# ============================================================
# Keyword Extractor
# ============================================================

class KeywordExtractor:
    """Multi-strategy keyword extraction engine."""

    def __init__(self):
        self.tfidf_engine = TFIDFEngine()

    def extract_tfidf(
        self, text: str, top_n: int = 10, use_bigrams: bool = True
    ) -> List[Tuple[str, float]]:
        """Extract keywords using TF-IDF.

        For single-document keyword extraction, uses sentence-level IDF.
        """
        sentences = TextPreprocessor.split_sentences(text)
        if not sentences:
            return []

        # Use sentences as "documents" for IDF calculation
        doc_tokens = []
        for sent in sentences:
            tokens = TextPreprocessor.remove_stop_words(
                TextPreprocessor.tokenize(sent)
            )
            doc_tokens.append(tokens)

        idf = self.tfidf_engine.inverse_document_frequency(doc_tokens)

        # Calculate TF-IDF for full document
        all_tokens = TextPreprocessor.remove_stop_words(
            TextPreprocessor.tokenize(text)
        )
        tfidf_scores = self.tfidf_engine.tfidf(all_tokens, idf)

        # Sort by score
        ranked = sorted(tfidf_scores.items(), key=lambda x: x[1], reverse=True)

        # Filter bigrams if not wanted
        if not use_bigrams:
            ranked = [(w, s) for w, s in ranked if len(w) <= 3 or not TextPreprocessor.ZH_CHAR_PATTERN.match(w)]

        return ranked[:top_n]

    def extract_frequency(
        self, text: str, top_n: int = 10
    ) -> List[Tuple[str, int]]:
        """Extract keywords by word frequency."""
        tokens = TextPreprocessor.remove_stop_words(
            TextPreprocessor.tokenize(text)
        )
        freq = Counter(tokens)
        return freq.most_common(top_n)

    def extract_positional(
        self, text: str, top_n: int = 10
    ) -> List[Tuple[str, float]]:
        """Extract keywords based on position-weighted scoring.

        Words appearing in the first and last sentences get higher scores.
        """
        sentences = TextPreprocessor.split_sentences(text)
        if not sentences:
            return []

        n = len(sentences)
        position_weights = {}
        for i, sent in enumerate(sentences):
            # First and last sentences get higher weight
            weight = 1.0
            if i == 0:
                weight = 3.0
            elif i == n - 1:
                weight = 2.0
            elif i < n * 0.2:
                weight = 1.5
            elif i > n * 0.8:
                weight = 1.5

            tokens = TextPreprocessor.remove_stop_words(
                TextPreprocessor.tokenize(sent)
            )
            for token in tokens:
                position_weights[token] = position_weights.get(token, 0) + weight

        ranked = sorted(
            position_weights.items(), key=lambda x: x[1], reverse=True
        )
        return ranked[:top_n]

    def extract_combined(
        self, text: str, top_n: int = 10,
        tfidf_weight: float = 0.5,
        freq_weight: float = 0.3,
        pos_weight: float = 0.2
    ) -> List[Tuple[str, float]]:
        """Extract keywords using combined scoring from multiple strategies."""
        tfidf_results = dict(self.extract_tfidf(text, top_n=top_n * 2))
        freq_results = dict(self.extract_frequency(text, top_n=top_n * 2))
        pos_results = dict(self.extract_positional(text, top_n=top_n * 2))

        # Normalize scores
        def normalize(d):
            if not d:
                return {}
            max_val = max(d.values()) if d else 1
            return {k: v / max_val for k, v in d.items()}

        tfidf_norm = normalize(tfidf_results)
        freq_norm = normalize(freq_results)
        pos_norm = normalize(pos_results)

        # Combine scores
        all_words = set(tfidf_norm) | set(freq_norm) | set(pos_norm)
        combined = {}
        for word in all_words:
            score = (
                tfidf_weight * tfidf_norm.get(word, 0) +
                freq_weight * freq_norm.get(word, 0) +
                pos_weight * pos_norm.get(word, 0)
            )
            combined[word] = round(score, 4)

        ranked = sorted(combined.items(), key=lambda x: x[1], reverse=True)
        return ranked[:top_n]


# ============================================================
# Readability Scorer
# ============================================================

class ReadabilityScorer:
    """Text readability scoring engine."""

    @staticmethod
    def flesch_reading_ease(text: str) -> float:
        """Calculate Flesch Reading Ease score (English).

        Higher score = easier to read.
        90-100: Very Easy, 60-70: Standard, 0-30: Very Difficult.
        """
        stats = TextStats
        words = stats.word_count(text)
        sentences = stats.sentence_count(text)
        syllables = ReadabilityScorer._count_syllables(text)

        if words == 0 or sentences == 0:
            return 0.0

        score = (
            206.835
            - 1.015 * (words / sentences)
            - 84.6 * (syllables / words)
        )
        return round(score, 2)

    @staticmethod
    def flesch_kincaid_grade(text: str) -> float:
        """Calculate Flesch-Kincaid Grade Level (English).

        Represents US school grade level needed to understand the text.
        """
        stats = TextStats
        words = stats.word_count(text)
        sentences = stats.sentence_count(text)
        syllables = ReadabilityScorer._count_syllables(text)

        if words == 0 or sentences == 0:
            return 0.0

        score = (
            0.39 * (words / sentences)
            + 11.8 * (syllables / words)
            - 15.59
        )
        return round(score, 2)

    @staticmethod
    def coleman_liau_index(text: str) -> float:
        """Calculate Coleman-Liau Index (English).

        Based on characters per word and sentences per word.
        """
        stats = TextStats
        words = stats.word_count(text)
        sentences = stats.sentence_count(text)
        chars = stats.character_count(text, include_spaces=False)

        if words == 0 or sentences == 0:
            return 0.0

        l = chars / words * 100  # avg letters per 100 words
        s = sentences / words * 100  # avg sentences per 100 words

        score = 0.0588 * l - 0.296 * s - 15.8
        return round(score, 2)

    @staticmethod
    def automated_readability_index(text: str) -> float:
        """Calculate Automated Readability Index (English)."""
        stats = TextStats
        words = stats.word_count(text)
        sentences = stats.sentence_count(text)
        avg_word_len = stats.avg_word_length(text)

        if sentences == 0:
            return 0.0

        score = 4.71 * avg_word_len + 0.5 * (words / sentences) - 21.43
        return round(score, 2)

    @staticmethod
    def _count_syllables(text: str) -> int:
        """Estimate syllable count for English text."""
        words = TextPreprocessor.WORD_PATTERN.findall(text.lower())
        total = 0
        for word in words:
            total += ReadabilityScorer._word_syllables(word)
        return total

    @staticmethod
    def _word_syllables(word: str) -> int:
        """Estimate syllable count for a single English word."""
        word = word.lower().strip()
        if len(word) <= 3:
            return 1

        word = re.sub(r'(?:[^laeiouy]es|ed|[^laeiouy]e)$', '', word)
        word = re.sub(r'^y', '', word)

        vowel_groups = re.findall(r'[aeiouy]+', word)
        count = len(vowel_groups)

        if word.endswith('e'):
            count = max(count - 1, 1)
        if word.endswith('le') and len(word) > 2 and word[-3] not in 'aeiouy':
            count += 1

        return max(count, 1)

    @classmethod
    def full_analysis(cls, text: str) -> Dict[str, Any]:
        """Get comprehensive readability analysis."""
        lang = TextPreprocessor.detect_language(text)
        result = {
            'language': lang,
            'flesch_reading_ease': cls.flesch_reading_ease(text),
            'flesch_kincaid_grade': cls.flesch_kincaid_grade(text),
            'coleman_liau_index': cls.coleman_liau_index(text),
            'automated_readability_index': cls.automated_readability_index(text),
        }

        # Add interpretation
        fre = result['flesch_reading_ease']
        if fre >= 90:
            level = 'Very Easy'
        elif fre >= 70:
            level = 'Easy'
        elif fre >= 60:
            level = 'Standard'
        elif fre >= 40:
            level = 'Fairly Difficult'
        elif fre >= 20:
            level = 'Difficult'
        else:
            level = 'Very Difficult'
        result['readability_level'] = level

        return result


# ============================================================
# Sentiment Analyzer
# ============================================================

class SentimentAnalyzer:
    """Lightweight rule-based sentiment analysis engine."""

    # Positive words (extended)
    POSITIVE_WORDS = frozenset({
        'good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic',
        'beautiful', 'love', 'happy', 'joy', 'perfect', 'best', 'awesome',
        'brilliant', 'outstanding', 'superb', 'magnificent', 'incredible',
        'remarkable', 'impressive', 'delightful', 'pleasant', 'enjoy',
        'success', 'successful', 'win', 'winning', 'positive', 'strong',
        'improve', 'improved', 'growth', 'benefit', 'advantage', 'gain',
        'achieve', 'achievement', 'innovative', 'efficient', 'effective',
        'reliable', 'powerful', 'exciting', 'remarkable', 'extraordinary',
        'exceptional', 'marvelous', 'terrific', 'fabulous', 'glorious',
        'splendid', 'stellar', 'phenomenal', 'triumph', 'victory',
        'recommend', 'recommended', 'valuable', 'helpful', 'useful',
        'comfortable', 'satisfying', 'satisfied', 'pleased', 'thrilled',
        'grateful', 'thankful', 'optimistic', 'hopeful', 'confident',
        'proud', 'inspired', 'motivated', 'enthusiastic', 'passionate',
        'elegant', 'graceful', 'charming', 'appealing', 'attractive',
        'generous', 'kind', 'friendly', 'warm', 'bright', 'fresh',
        'clean', 'clear', 'simple', 'fast', 'quick', 'easy', 'smart',
        'intelligent', 'clever', 'creative', 'talented', 'skilled',
        '好', '棒', '优秀', '出色', '精彩', '美丽', '快乐', '幸福',
        '成功', '完美', '赞', '厉害', '强大', '创新', '高效', '优质',
        '满意', '喜欢', '热爱', '推荐', '值得', '不错', '很好', '很好',
        '真好', '太好了', '了不起', '了不起', '非常好', '特别好', '极好',
    })

    # Negative words (extended)
    NEGATIVE_WORDS = frozenset({
        'bad', 'terrible', 'horrible', 'awful', 'poor', 'worst', 'hate',
        'ugly', 'fail', 'failure', 'wrong', 'error', 'problem', 'issue',
        'bug', 'crash', 'broken', 'damage', 'destroy', 'loss', 'lose',
        'losing', 'negative', 'weak', 'slow', 'difficult', 'hard',
        'complex', 'complicated', 'confusing', 'frustrating', 'annoying',
        'disappointing', 'disappointed', 'painful', 'boring', 'dull',
        'useless', 'worthless', 'terrible', 'pathetic', 'miserable',
        'dreadful', 'disgusting', 'horrendous', 'atrocious', 'abysmal',
        'appalling', 'catastrophic', 'disastrous', 'tragic', 'devastating',
        'ruin', 'ruined', 'waste', 'wasted', 'suck', 'sucks', 'crap',
        'garbage', 'trash', 'junk', 'scam', 'fraud', 'fake', 'lie',
        'dangerous', 'risky', 'unsafe', 'unreliable', 'unstable',
        'expensive', 'overpriced', 'cheap', 'low', 'poor', 'inferior',
        'decline', 'decrease', 'drop', 'fall', 'collapse', 'crisis',
        'threat', 'risk', 'warning', 'alert', 'concern', 'worry',
        '差', '糟糕', '坏', '失败', '错误', '问题', '困难', '复杂',
        '讨厌', '失望', '无聊', '没用', '垃圾', '危险', '风险',
        '担心', '焦虑', '不好', '很差', '太差', '不行', '可怕',
        '恶心', '难受', '痛苦', '悲惨', '浪费', '损失', '缺陷',
    })

    # Intensifiers
    INTENSIFIERS = {
        'very': 1.5, 'extremely': 2.0, 'really': 1.5, 'absolutely': 2.0,
        'totally': 1.8, 'completely': 1.8, 'utterly': 2.0, 'incredibly': 2.0,
        'remarkably': 1.8, 'exceptionally': 2.0, 'particularly': 1.5,
        'especially': 1.5, 'highly': 1.8, 'super': 1.8, 'so': 1.3,
        '太': 1.8, '非常': 2.0, '极其': 2.0, '特别': 1.8, '十分': 1.8,
        '相当': 1.5, '真的': 1.5, '真的': 1.5,
    }

    # Negators
    NEGATORS = frozenset({
        'not', 'no', 'never', 'neither', 'nobody', 'nothing', 'nowhere',
        'nor', "n't", 'cannot', "don't", "doesn't", "didn't", "won't",
        "wouldn't", "shouldn't", "couldn't", "isn't", "aren't", "wasn't",
        "weren't", "haven't", "hasn't", "hadn't",
        '不', '没', '没有', '无', '非', '未', '别', '莫', '勿',
    })

    @classmethod
    def analyze(cls, text: str) -> Dict[str, Any]:
        """Analyze sentiment of text.

        Returns:
            Dict with 'score' (-1 to 1), 'label', 'positive_count',
            'negative_count', and 'details'.
        """
        tokens = TextPreprocessor.tokenize_words(text.lower())
        positive_count = 0
        negative_count = 0
        positive_words_found = []
        negative_words_found = []

        i = 0
        while i < len(tokens):
            token = tokens[i]
            intensity = 1.0

            # Check for intensifier before the word
            if i > 0 and tokens[i - 1] in cls.INTENSIFIERS:
                intensity = cls.INTENSIFIERS[tokens[i - 1]]

            # Check for negator before the word
            negated = False
            if i > 0 and tokens[i - 1] in cls.NEGATORS:
                negated = True

            if token in cls.POSITIVE_WORDS:
                if negated:
                    negative_count += intensity
                    negative_words_found.append(f"not {token}")
                else:
                    positive_count += intensity
                    positive_words_found.append(token)
            elif token in cls.NEGATIVE_WORDS:
                if negated:
                    positive_count += intensity * 0.5
                    positive_words_found.append(f"not {token}")
                else:
                    negative_count += intensity
                    negative_words_found.append(token)

            i += 1

        total = positive_count + negative_count
        if total == 0:
            score = 0.0
            label = 'Neutral'
        else:
            score = (positive_count - negative_count) / total
            if score > 0.3:
                label = 'Positive'
            elif score < -0.3:
                label = 'Negative'
            else:
                label = 'Neutral'

        return {
            'score': round(score, 4),
            'label': label,
            'positive_count': round(positive_count, 2),
            'negative_count': round(negative_count, 2),
            'positive_words': positive_words_found[:10],
            'negative_words': negative_words_found[:10],
        }


# ============================================================
# Text Comparator
# ============================================================

class TextComparator:
    """Text similarity and comparison engine."""

    @staticmethod
    def jaccard_similarity(text1: str, text2: str) -> float:
        """Calculate Jaccard similarity between two texts."""
        tokens1 = set(TextPreprocessor.tokenize(text1.lower()))
        tokens2 = set(TextPreprocessor.tokenize(text2.lower()))
        if not tokens1 and not tokens2:
            return 1.0
        intersection = tokens1 & tokens2
        union = tokens1 | tokens2
        return len(intersection) / len(union) if union else 0.0

    @staticmethod
    def cosine_similarity(text1: str, text2: str) -> float:
        """Calculate cosine similarity between two texts."""
        tokens1 = TextPreprocessor.tokenize(text1.lower())
        tokens2 = TextPreprocessor.tokenize(text2.lower())
        counter1 = Counter(tokens1)
        counter2 = Counter(tokens2)
        all_words = set(counter1.keys()) | set(counter2.keys())
        if not all_words:
            return 1.0
        dot = sum(counter1[w] * counter2[w] for w in all_words)
        norm1 = math.sqrt(sum(v ** 2 for v in counter1.values()))
        norm2 = math.sqrt(sum(v ** 2 for v in counter2.values()))
        if norm1 == 0 or norm2 == 0:
            return 0.0
        return dot / (norm1 * norm2)

    @staticmethod
    def longest_common_subsequence(text1: str, text2: str) -> int:
        """Calculate length of longest common subsequence."""
        m, n = len(text1), len(text2)
        if m == 0 or n == 0:
            return 0
        # Use space-optimized DP
        prev = [0] * (n + 1)
        curr = [0] * (n + 1)
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    curr[j] = prev[j - 1] + 1
                else:
                    curr[j] = max(prev[j], curr[j - 1])
            prev, curr = curr, [0] * (n + 1)
        return prev[n]

    @staticmethod
    def similarity_ratio(text1: str, text2: str) -> float:
        """Calculate similarity ratio based on LCS."""
        lcs = TextComparator.longest_common_subsequence(text1, text2)
        max_len = max(len(text1), len(text2))
        return lcs / max_len if max_len > 0 else 1.0


# ============================================================
# Batch Processor
# ============================================================

class BatchProcessor:
    """Batch text processing engine."""

    @staticmethod
    def batch_summarize(
        texts: List[str], num_sentences: int = 3
    ) -> List[str]:
        """Summarize multiple texts."""
        summarizer = TextRankSummarizer()
        return [summarizer.summarize(t, num_sentences) for t in texts]

    @staticmethod
    def batch_keywords(
        texts: List[str], top_n: int = 10
    ) -> List[List[Tuple[str, float]]]:
        """Extract keywords from multiple texts."""
        extractor = KeywordExtractor()
        return [extractor.extract_combined(t, top_n) for t in texts]

    @staticmethod
    def batch_sentiment(
        texts: List[str]
    ) -> List[Dict[str, Any]]:
        """Analyze sentiment of multiple texts."""
        return [SentimentAnalyzer.analyze(t) for t in texts]

    @staticmethod
    def batch_stats(texts: List[str]) -> List[Dict[str, Any]]:
        """Get statistics for multiple texts."""
        return [TextStats.full_stats(t) for t in texts]


# ============================================================
# Main Pipeline (Unified API)
# ============================================================

class TextPulse:
    """Unified text intelligence pipeline.

    Provides a simple API for all text analysis capabilities.
    """

    def __init__(self):
        self.summarizer = TextRankSummarizer()
        self.keyword_extractor = KeywordExtractor()
        self.readability_scorer = ReadabilityScorer()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.comparator = TextComparator()
        self.stats = TextStats()

    def analyze(self, text: str) -> Dict[str, Any]:
        """Run comprehensive text analysis.

        Returns a dict with summary, keywords, sentiment,
        readability, and statistics.
        """
        return {
            'summary': self.summarizer.summarize(text),
            'keywords': self.keyword_extractor.extract_combined(text),
            'sentiment': self.sentiment_analyzer.analyze(text),
            'readability': self.readability_scorer.full_analysis(text),
            'statistics': self.stats.full_stats(text),
        }

    def quick_summary(self, text: str, num_sentences: int = 3) -> str:
        """Generate a quick summary."""
        return self.summarizer.summarize(text, num_sentences)

    def extract_keywords(self, text: str, top_n: int = 10) -> List[Tuple[str, float]]:
        """Extract keywords using combined strategy."""
        return self.keyword_extractor.extract_combined(text, top_n)

    def analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """Analyze text sentiment."""
        return self.sentiment_analyzer.analyze(text)

    def score_readability(self, text: str) -> Dict[str, Any]:
        """Score text readability."""
        return self.readability_scorer.full_analysis(text)

    def get_stats(self, text: str) -> Dict[str, Any]:
        """Get text statistics."""
        return self.stats.full_stats(text)

    def compare(self, text1: str, text2: str) -> Dict[str, float]:
        """Compare two texts for similarity."""
        return {
            'jaccard': round(self.comparator.jaccard_similarity(text1, text2), 4),
            'cosine': round(self.comparator.cosine_similarity(text1, text2), 4),
            'lcs_ratio': round(self.comparator.similarity_ratio(text1, text2), 4),
        }


# ============================================================
# CLI Interface
# ============================================================

def create_parser() -> argparse.ArgumentParser:
    """Create CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog='textpulse',
        description='TextPulse - Lightweight Text Intelligence Engine | 轻量级文本智能分析引擎',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  textpulse analyze "Your text here"
  textpulse summarize "Your long text..." --sentences 3
  textpulse keywords "Your text here" --top 10
  textpulse sentiment "I love this product!"
  textpulse readability "Your text here"
  textpulse stats "Your text here"
  textpulse compare "Text one" "Text two"
  textpulse analyze-file document.txt
  textpulse analyze-file document.txt --output result.json
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Analyze command
    analyze_parser = subparsers.add_parser('analyze', help='Full text analysis')
    analyze_parser.add_argument('text', help='Text to analyze')
    analyze_parser.add_argument('--output', '-o', help='Output file path (JSON)')

    # Summarize command
    sum_parser = subparsers.add_parser('summarize', help='Extractive summarization')
    sum_parser.add_argument('text', help='Text to summarize')
    sum_parser.add_argument('--sentences', '-s', type=int, default=3,
                            help='Number of sentences in summary (default: 3)')
    sum_parser.add_argument('--output', '-o', help='Output file path')

    # Keywords command
    kw_parser = subparsers.add_parser('keywords', help='Keyword extraction')
    kw_parser.add_argument('text', help='Text to extract keywords from')
    kw_parser.add_argument('--top', '-n', type=int, default=10,
                           help='Number of keywords (default: 10)')
    kw_parser.add_argument('--strategy', choices=['tfidf', 'frequency', 'positional', 'combined'],
                           default='combined', help='Extraction strategy')
    kw_parser.add_argument('--output', '-o', help='Output file path')

    # Sentiment command
    sent_parser = subparsers.add_parser('sentiment', help='Sentiment analysis')
    sent_parser.add_argument('text', help='Text to analyze')
    sent_parser.add_argument('--output', '-o', help='Output file path')

    # Readability command
    read_parser = subparsers.add_parser('readability', help='Readability scoring')
    read_parser.add_argument('text', help='Text to score')
    read_parser.add_argument('--output', '-o', help='Output file path')

    # Stats command
    stats_parser = subparsers.add_parser('stats', help='Text statistics')
    stats_parser.add_argument('text', help='Text to analyze')
    stats_parser.add_argument('--output', '-o', help='Output file path')

    # Compare command
    cmp_parser = subparsers.add_parser('compare', help='Compare two texts')
    cmp_parser.add_argument('text1', help='First text')
    cmp_parser.add_argument('text2', help='Second text')
    cmp_parser.add_argument('--output', '-o', help='Output file path')

    # Analyze file command
    file_parser = subparsers.add_parser('analyze-file', help='Analyze a text file')
    file_parser.add_argument('filepath', help='Path to text file')
    file_parser.add_argument('--output', '-o', help='Output file path (JSON)')

    return parser


def run_cli():
    """Run the CLI interface."""
    parser = create_parser()
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(0)

    tp = TextPulse()

    if args.command == 'analyze':
        result = tp.analyze(args.text)
        _output_result(result, args.output)

    elif args.command == 'summarize':
        result = tp.summarizer.summarize(args.text, args.sentences)
        _output_result({'summary': result}, args.output, raw=True)

    elif args.command == 'keywords':
        if args.strategy == 'tfidf':
            result = tp.keyword_extractor.extract_tfidf(args.text, args.top)
        elif args.strategy == 'frequency':
            result = tp.keyword_extractor.extract_frequency(args.text, args.top)
        elif args.strategy == 'positional':
            result = tp.keyword_extractor.extract_positional(args.text, args.top)
        else:
            result = tp.keyword_extractor.extract_combined(args.text, args.top)
        _output_result({'keywords': result}, args.output)

    elif args.command == 'sentiment':
        result = tp.sentiment_analyzer.analyze(args.text)
        _output_result(result, args.output)

    elif args.command == 'readability':
        result = tp.readability_scorer.full_analysis(args.text)
        _output_result(result, args.output)

    elif args.command == 'stats':
        result = tp.stats.full_stats(args.text)
        _output_result(result, args.output)

    elif args.command == 'compare':
        result = tp.compare(args.text1, args.text2)
        _output_result(result, args.output)

    elif args.command == 'analyze-file':
        filepath = args.filepath
        if not os.path.exists(filepath):
            print(f"Error: File not found: {filepath}", file=sys.stderr)
            sys.exit(1)
        with open(filepath, 'r', encoding='utf-8') as f:
            text = f.read()
        result = tp.analyze(text)
        _output_result(result, args.output)


def _output_result(result: Any, output_path: Optional[str] = None, raw: bool = False):
    """Output result to stdout or file."""
    if output_path:
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"Result saved to: {output_path}")
    else:
        if raw:
            if isinstance(result, dict) and 'summary' in result:
                print(result['summary'])
            else:
                print(result)
        else:
            print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    run_cli()
