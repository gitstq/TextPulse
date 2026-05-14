"""Tests for TextPulse engine."""

import sys
import os
import json

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from textpulse.engine import (
    TextPreprocessor, TextStats, TFIDFEngine, TextRankSummarizer,
    KeywordExtractor, ReadabilityScorer, SentimentAnalyzer,
    TextComparator, TextPulse, BatchProcessor
)


# ============================================================
# Test Data
# ============================================================

SAMPLE_EN_TEXT = """
Artificial intelligence has transformed the technology industry in remarkable ways.
Machine learning algorithms can now process vast amounts of data with incredible speed.
Natural language processing enables computers to understand and generate human language.
Deep learning models have achieved breakthrough results in image recognition and speech synthesis.
The applications of AI span healthcare, finance, transportation, and entertainment.
Researchers continue to push the boundaries of what artificial intelligence can accomplish.
Ethical considerations around AI development have become increasingly important.
The future of AI promises even more innovative solutions to complex global challenges.
"""

SAMPLE_ZH_TEXT = """
人工智能以惊人的方式改变了科技行业。机器学习算法现在能够以令人难以置信的速度处理大量数据。
自然语言处理使计算机能够理解和生成人类语言。深度学习模型在图像识别和语音合成方面取得了突破性成果。
人工智能的应用涵盖医疗保健、金融、交通和娱乐。研究人员不断突破人工智能所能实现的边界。
围绕人工智能开发的伦理考量变得越来越重要。人工智能的未来承诺为复杂的全球挑战提供更多创新解决方案。
"""

SAMPLE_SENTIMENT_POSITIVE = """
This is an absolutely amazing product! I really love the design and the performance is outstanding.
The customer service was incredibly helpful and friendly. I would highly recommend this to everyone.
The quality is excellent and the price is very reasonable. Best purchase I have made this year!
"""

SAMPLE_SENTIMENT_NEGATIVE = """
This is a terrible product. It broke after just one week of use. The quality is extremely poor
and the customer service was completely unhelpful. I would not recommend this to anyone.
It was a waste of money and a huge disappointment. The worst purchase I have ever made.
"""

SAMPLE_SENTIMENT_MIXED = """
The product has some good features but also several problems. The design is beautiful and
the interface is user-friendly. However, the performance is slow and it crashes frequently.
The price is reasonable but the build quality could be better. Overall, it is an average product
with room for significant improvement.
"""


# ============================================================
# Test Functions
# ============================================================

def test_text_preprocessor():
    """Test text preprocessing functions."""
    print("Testing TextPreprocessor...")

    # Test clean_text
    html_text = "<p>Hello <b>World</b></p>"
    cleaned = TextPreprocessor.clean_text(html_text)
    assert "Hello" in cleaned and "World" in cleaned

    # Test split_sentences
    sentences = TextPreprocessor.split_sentences(SAMPLE_EN_TEXT.strip())
    assert len(sentences) >= 6

    # Test tokenize
    tokens = TextPreprocessor.tokenize("Hello world, this is a test!")
    assert 'hello' in tokens
    assert 'world' in tokens
    assert 'test' in tokens

    # Test Chinese tokenization
    zh_tokens = TextPreprocessor.tokenize("人工智能改变了世界")
    assert len(zh_tokens) > 0

    # Test stop words
    assert TextPreprocessor.is_stop_word('the')
    assert TextPreprocessor.is_stop_word('的')
    assert not TextPreprocessor.is_stop_word('python')

    # Test language detection
    assert TextPreprocessor.detect_language(SAMPLE_EN_TEXT) == 'en'
    assert TextPreprocessor.detect_language(SAMPLE_ZH_TEXT) == 'zh'

    print("  ✓ TextPreprocessor tests passed")


def test_text_stats():
    """Test text statistics."""
    print("Testing TextStats...")

    stats = TextStats.full_stats(SAMPLE_EN_TEXT)
    assert stats['words'] > 0
    assert stats['sentences'] > 0
    assert stats['paragraphs'] >= 1
    assert stats['characters'] > 0
    assert stats['reading_time_minutes'] > 0
    assert 0 < stats['lexical_diversity'] <= 1

    print("  ✓ TextStats tests passed")


def test_tfidf_engine():
    """Test TF-IDF engine."""
    print("Testing TFIDFEngine...")

    docs = [
        TextPreprocessor.tokenize("machine learning algorithms process data"),
        TextPreprocessor.tokenize("deep learning neural networks"),
        TextPreprocessor.tokenize("machine learning and deep learning"),
    ]

    idf = TFIDFEngine.inverse_document_frequency(docs)
    assert len(idf) > 0

    tokens = TextPreprocessor.tokenize("machine learning algorithms")
    tfidf = TFIDFEngine.tfidf(tokens, idf)
    assert len(tfidf) > 0

    print("  ✓ TFIDFEngine tests passed")


def test_summarizer():
    """Test TextRank summarizer."""
    print("Testing TextRankSummarizer...")

    summarizer = TextRankSummarizer()

    # Test English summarization
    summary = summarizer.summarize(SAMPLE_EN_TEXT.strip(), num_sentences=3)
    assert len(summary) > 0
    assert len(summary) < len(SAMPLE_EN_TEXT)

    # Test with scores
    scored = summarizer.summarize_with_scores(SAMPLE_EN_TEXT.strip(), num_sentences=3)
    assert len(scored) == 3
    assert all('sentence' in s and 'score' in s for s in scored)

    # Test Chinese summarization
    zh_summary = summarizer.summarize(SAMPLE_ZH_TEXT.strip(), num_sentences=2)
    assert len(zh_summary) > 0

    print("  ✓ TextRankSummarizer tests passed")


def test_keyword_extractor():
    """Test keyword extraction."""
    print("Testing KeywordExtractor...")

    extractor = KeywordExtractor()

    # Test TF-IDF extraction
    tfidf_kw = extractor.extract_tfidf(SAMPLE_EN_TEXT, top_n=5)
    assert len(tfidf_kw) > 0
    assert all(isinstance(kw, tuple) and len(kw) == 2 for kw in tfidf_kw)

    # Test frequency extraction
    freq_kw = extractor.extract_frequency(SAMPLE_EN_TEXT, top_n=5)
    assert len(freq_kw) > 0

    # Test positional extraction
    pos_kw = extractor.extract_positional(SAMPLE_EN_TEXT, top_n=5)
    assert len(pos_kw) > 0

    # Test combined extraction
    combined_kw = extractor.extract_combined(SAMPLE_EN_TEXT, top_n=10)
    assert len(combined_kw) > 0

    print("  ✓ KeywordExtractor tests passed")


def test_readability_scorer():
    """Test readability scoring."""
    print("Testing ReadabilityScorer...")

    analysis = ReadabilityScorer.full_analysis(SAMPLE_EN_TEXT)
    assert 'flesch_reading_ease' in analysis
    assert 'flesch_kincaid_grade' in analysis
    assert 'coleman_liau_index' in analysis
    assert 'automated_readability_index' in analysis
    assert 'readability_level' in analysis

    # Test syllable counting
    syllables = ReadabilityScorer._count_syllables("hello world testing")
    assert syllables > 0

    print("  ✓ ReadabilityScorer tests passed")


def test_sentiment_analyzer():
    """Test sentiment analysis."""
    print("Testing SentimentAnalyzer...")

    # Positive text
    pos_result = SentimentAnalyzer.analyze(SAMPLE_SENTIMENT_POSITIVE)
    assert pos_result['label'] == 'Positive'
    assert pos_result['score'] > 0

    # Negative text
    neg_result = SentimentAnalyzer.analyze(SAMPLE_SENTIMENT_NEGATIVE)
    assert neg_result['label'] == 'Negative'
    assert neg_result['score'] < 0

    # Mixed text
    mix_result = SentimentAnalyzer.analyze(SAMPLE_SENTIMENT_MIXED)
    assert mix_result['label'] in ('Neutral', 'Positive', 'Negative')

    # Neutral text
    neutral_result = SentimentAnalyzer.analyze("The meeting is at 3 PM on Friday.")
    assert neutral_result['label'] == 'Neutral'

    print("  ✓ SentimentAnalyzer tests passed")


def test_text_comparator():
    """Test text comparison."""
    print("Testing TextComparator...")

    # Same text
    assert TextComparator.jaccard_similarity("hello world", "hello world") == 1.0
    assert abs(TextComparator.cosine_similarity("hello world", "hello world") - 1.0) < 1e-9

    # Different text
    jaccard = TextComparator.jaccard_similarity("hello world", "foo bar baz")
    assert 0 <= jaccard < 1

    cosine = TextComparator.cosine_similarity("hello world", "foo bar baz")
    assert 0 <= cosine < 1

    # LCS
    lcs = TextComparator.longest_common_subsequence("hello", "hallo")
    assert lcs > 0

    print("  ✓ TextComparator tests passed")


def test_textpulse_pipeline():
    """Test unified TextPulse pipeline."""
    print("Testing TextPulse pipeline...")

    tp = TextPulse()

    # Full analysis
    result = tp.analyze(SAMPLE_EN_TEXT)
    assert 'summary' in result
    assert 'keywords' in result
    assert 'sentiment' in result
    assert 'readability' in result
    assert 'statistics' in result

    # Individual methods
    summary = tp.quick_summary(SAMPLE_EN_TEXT, num_sentences=2)
    assert len(summary) > 0

    keywords = tp.extract_keywords(SAMPLE_EN_TEXT, top_n=5)
    assert len(keywords) > 0

    sentiment = tp.analyze_sentiment(SAMPLE_SENTIMENT_POSITIVE)
    assert sentiment['label'] == 'Positive'

    readability = tp.score_readability(SAMPLE_EN_TEXT)
    assert 'flesch_reading_ease' in readability

    stats = tp.get_stats(SAMPLE_EN_TEXT)
    assert stats['words'] > 0

    comparison = tp.compare("hello world", "hello world")
    assert comparison['jaccard'] == 1.0

    print("  ✓ TextPulse pipeline tests passed")


def test_batch_processor():
    """Test batch processing."""
    print("Testing BatchProcessor...")

    texts = [SAMPLE_EN_TEXT, SAMPLE_ZH_TEXT, SAMPLE_SENTIMENT_POSITIVE]

    summaries = BatchProcessor.batch_summarize(texts, num_sentences=2)
    assert len(summaries) == 3

    keywords = BatchProcessor.batch_keywords(texts, top_n=5)
    assert len(keywords) == 3

    sentiments = BatchProcessor.batch_sentiment(texts)
    assert len(sentiments) == 3

    stats = BatchProcessor.batch_stats(texts)
    assert len(stats) == 3

    print("  ✓ BatchProcessor tests passed")


def test_chinese_support():
    """Test Chinese language support."""
    print("Testing Chinese language support...")

    # Chinese text analysis
    tp = TextPulse()
    result = tp.analyze(SAMPLE_ZH_TEXT)

    assert result['statistics']['language'] == 'zh'
    assert result['summary'] is not None
    assert len(result['keywords']) > 0

    # Chinese sentiment
    zh_pos = SentimentAnalyzer.analyze("这个产品非常好，我非常喜欢！")
    assert zh_pos['label'] == 'Positive'

    zh_neg = SentimentAnalyzer.analyze("这个产品太差了，非常失望。")
    assert zh_neg['label'] == 'Negative'

    print("  ✓ Chinese support tests passed")


def test_edge_cases():
    """Test edge cases."""
    print("Testing edge cases...")

    tp = TextPulse()

    # Empty text
    empty_result = tp.analyze("")
    assert empty_result is not None

    # Very short text
    short_result = tp.analyze("Hello")
    assert short_result is not None

    # Single sentence
    single = tp.summarizer.summarize("This is a single sentence.", num_sentences=1)
    assert len(single) > 0

    # Special characters
    special = TextPreprocessor.clean_text("<p>Test &amp; &lt;special&gt; chars</p>")
    assert '&' in special

    print("  ✓ Edge case tests passed")


# ============================================================
# Run All Tests
# ============================================================

def run_all_tests():
    """Run all test suites."""
    print("=" * 60)
    print("TextPulse Test Suite v1.0.0")
    print("=" * 60)
    print()

    tests = [
        test_text_preprocessor,
        test_text_stats,
        test_tfidf_engine,
        test_summarizer,
        test_keyword_extractor,
        test_readability_scorer,
        test_sentiment_analyzer,
        test_text_comparator,
        test_textpulse_pipeline,
        test_batch_processor,
        test_chinese_support,
        test_edge_cases,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"  ✗ {test.__name__} FAILED: {e}")
            failed += 1

    print()
    print("=" * 60)
    print(f"Results: {passed} passed, {failed} failed, {passed + failed} total")
    print("=" * 60)

    return failed == 0


if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)
