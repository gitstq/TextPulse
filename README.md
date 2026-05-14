<p align="center">
  <a href="https://github.com/gitstq/TextPulse">
    <img src="https://img.shields.io/badge/TextPulse-v1.0.0-blue?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSJ3aGl0ZSIgc3Ryb2tlLXdpZHRoPSIyIiBzdHJva2UtbGluZWNhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiPjxwYXRoIGQ9Ik0xMiAyTDIgN2wxMCA1IDEwLTV6Ii8+PHBhdGggZD0iTTIgMTdsMTAgNSAxMC01Ii8+PHBhdGggZD0iTTIgMTJsMTAgNSAxMC01Ii8+PC9zdmc+" alt="TextPulse">
  </a>
</p>

<p align="center">
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-%3E%3D3.8-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"></a>
  <a href="https://pypi.org/project/textpulse/"><img src="https://img.shields.io/badge/PyPI-textpulse-FF6F00?style=flat-square&logo=pypi&logoColor=white" alt="PyPI"></a>
  <a href="https://github.com/gitstq/TextPulse/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-brightgreen?style=flat-square" alt="License"></a>
  <a href="https://github.com/gitstq/TextPulse"><img src="https://img.shields.io/badge/Dependencies-0-4CAF50?style=flat-square" alt="Zero Dependencies"></a>
  <a href="https://github.com/gitstq/TextPulse"><img src="https://img.shields.io/badge/Platform-Cross%20Platform-9C27B0?style=flat-square" alt="Cross Platform"></a>
</p>

<p align="center">
  <a href="#简体中文">简体中文</a> &nbsp;|&nbsp;
  <a href="#繁體中文">繁體中文</a> &nbsp;|&nbsp;
  <a href="#english">English</a>
</p>

---

<a id="简体中文"></a>

# 🎉 TextPulse - 轻量级文本智能分析引擎

> 📌 一行代码，解锁文本智能分析的全部能力。零外部依赖，纯 Python 标准库实现，原生中英文双语支持。

**TextPulse** 是一款轻量级、零依赖的文本智能分析引擎，提供从摘要提取、关键词抽取、可读性评分到情感分析的全方位文本处理能力。无论你是需要在后端服务中嵌入文本分析功能，还是想在命令行中快速处理文本，TextPulse 都能胜任。

```python
from textpulse import TextPulse

tp = TextPulse()
result = tp.analyze("你的文本内容")
# 一行调用，获取摘要、关键词、情感、可读性、统计等全部分析结果
```

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🔍 **TextRank 抽取式摘要** | 基于图排序算法，智能提取核心句子，支持中英文 |
| 🏷️ **多策略关键词提取** | TF-IDF / 词频 / 位置加权 / 组合策略，灵活切换 |
| 📊 **文本可读性评分** | Flesch Reading Ease、Flesch-Kincaid Grade、Coleman-Liau Index、ARI 四维评估 |
| 💗 **情感分析** | 基于规则引擎，支持中英文，内置强度修饰词与否定词处理 |
| 📈 **文本统计** | 字符数、词数、句数、段落数、阅读时间、词汇多样性等 |
| 🔗 **文本相似度比较** | Jaccard 相似度、余弦相似度、最长公共子序列三种算法 |
| ⚡ **批量处理引擎** | 支持多文本并行批量处理，高效便捷 |
| 🛠️ **统一 Pipeline API** | `TextPulse` 类一站式调用所有分析能力 |
| 💻 **完整 CLI 工具** | 功能完备的命令行工具，支持文件输入与 JSON 输出 |
| 🪶 **零外部依赖** | 纯 Python 标准库实现，安装即用，无任何第三方依赖 |
| 🌐 **中英文原生支持** | 自动语言检测，中英文文本开箱即用 |

---

## 🚀 快速开始

### 📦 安装

```bash
# 从 PyPI 安装（推荐）
pip install textpulse

# 从源码安装
git clone https://github.com/gitstq/TextPulse.git
cd TextPulse
pip install .
```

> **环境要求：** Python >= 3.8，无需安装任何额外依赖。

### 🎯 30 秒上手

**命令行方式：**

```bash
# 一键综合分析
textpulse analyze "TextPulse 是一款轻量级的文本智能分析引擎，提供摘要提取、关键词抽取、可读性评分和情感分析等全方位文本处理能力。"

# 提取摘要
textpulse summarize "这是一段很长的文本..." --sentences 3

# 提取关键词
textpulse keywords "你的文本内容" --top 10 --strategy combined

# 情感分析
textpulse sentiment "这个产品真的太棒了！"

# 可读性评分
textpulse readability "The quick brown fox jumps over the lazy dog."

# 文本统计
textpulse stats "你的文本内容"

# 文本相似度比较
textpulse compare "文本一" "文本二"

# 分析文件并输出 JSON
textpulse analyze-file document.txt --output result.json
```

**Python API 方式：**

```python
from textpulse import TextPulse

tp = TextPulse()

# 一键综合分析
result = tp.analyze("TextPulse 是一款轻量级的文本智能分析引擎。")
print(result)
# => {'summary': '...', 'keywords': [...], 'sentiment': {...}, 'readability': {...}, 'statistics': {...}}

# 快速摘要
summary = tp.quick_summary("这是一段很长的文本...", num_sentences=3)
print(summary)

# 关键词提取
keywords = tp.extract_keywords("你的文本内容", top_n=10)
print(keywords)
# => [('关键词1', 0.85), ('关键词2', 0.72), ...]

# 情感分析
sentiment = tp.analyze_sentiment("这个产品真的太棒了！")
print(sentiment)
# => {'score': 0.75, 'label': 'Positive', ...}

# 可读性评分
readability = tp.score_readability("Your text here")
print(readability)

# 文本统计
stats = tp.get_stats("你的文本内容")
print(stats)

# 文本相似度比较
similarity = tp.compare("文本一", "文本二")
print(similarity)
# => {'jaccard': 0.35, 'cosine': 0.62, 'lcs_ratio': 0.48}
```

---

## 📖 详细使用指南

### 💻 CLI 命令行工具

TextPulse 提供了功能完备的命令行工具 `textpulse`，安装后即可使用。

#### 综合分析 `analyze`

对文本执行全维度分析，返回摘要、关键词、情感、可读性和统计信息。

```bash
textpulse analyze "你的文本内容"
textpulse analyze "Your text here" --output result.json
```

#### 抽取式摘要 `summarize`

基于 TextRank 算法提取核心句子，生成摘要。

```bash
textpulse summarize "你的长文本..." --sentences 3
textpulse summarize "Long text..." -s 5 --output summary.json
```

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--sentences`, `-s` | 摘要包含的句子数 | 3 |
| `--output`, `-o` | 输出文件路径（JSON） | - |

#### 关键词提取 `keywords`

支持四种提取策略，灵活应对不同场景。

```bash
# 组合策略（推荐）
textpulse keywords "你的文本" --top 10 --strategy combined

# TF-IDF 策略
textpulse keywords "你的文本" --strategy tfidf

# 词频策略
textpulse keywords "你的文本" --strategy frequency

# 位置加权策略
textpulse keywords "你的文本" --strategy positional
```

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--top`, `-n` | 返回的关键词数量 | 10 |
| `--strategy` | 提取策略：`tfidf` / `frequency` / `positional` / `combined` | `combined` |
| `--output`, `-o` | 输出文件路径（JSON） | - |

#### 情感分析 `sentiment`

基于规则引擎的情感分析，支持中英文，内置强度修饰词和否定词处理。

```bash
textpulse sentiment "这个产品真的太棒了！"
textpulse sentiment "This is absolutely terrible!" --output sentiment.json
```

#### 可读性评分 `readability`

提供四种经典可读性指标的评分。

```bash
textpulse readability "Your text here"
textpulse readability "Your text here" --output readability.json
```

返回指标：
- **Flesch Reading Ease** - 阅读容易度（越高越易读）
- **Flesch-Kincaid Grade** - 美国学校年级水平
- **Coleman-Liau Index** - 基于字符和句子密度
- **Automated Readability Index** - 自动可读性指数

#### 文本统计 `stats`

获取文本的全面统计信息。

```bash
textpulse stats "你的文本内容"
```

返回信息包括：字符数、词数、句数、段落数、平均词长、平均句长、词汇多样性、阅读时间等。

#### 文本相似度比较 `compare`

使用三种算法比较两段文本的相似度。

```bash
textpulse compare "文本一" "文本二"
```

返回指标：
- **Jaccard 相似度** - 基于词集的交并比
- **余弦相似度** - 基于词频向量的夹角余弦
- **LCS 比率** - 基于最长公共子序列

#### 文件分析 `analyze-file`

直接分析文本文件，支持输出为 JSON。

```bash
textpulse analyze-file document.txt
textpulse analyze-file document.txt --output result.json
```

### 🐍 Python API

#### 统一入口：TextPulse 类

`TextPulse` 是所有分析能力的统一入口，一行初始化即可使用全部功能。

```python
from textpulse import TextPulse

tp = TextPulse()

# 全维度综合分析
result = tp.analyze("你的文本内容")
print(result)
```

`analyze()` 返回结果示例：

```json
{
  "summary": "TextPulse 是一款轻量级的文本智能分析引擎。",
  "keywords": [["文本", 0.85], ["分析", 0.72], ["引擎", 0.68]],
  "sentiment": {
    "score": 0.5,
    "label": "Positive",
    "positive_count": 2.0,
    "negative_count": 0.0,
    "positive_words": ["棒"],
    "negative_words": []
  },
  "readability": {
    "language": "zh",
    "flesch_reading_ease": 78.5,
    "flesch_kincaid_grade": 5.2,
    "coleman_liau_index": 6.8,
    "automated_readability_index": 5.5,
    "readability_level": "Easy"
  },
  "statistics": {
    "language": "zh",
    "characters": 42,
    "characters_no_spaces": 42,
    "words": 18,
    "sentences": 1,
    "paragraphs": 1,
    "avg_word_length": 2.33,
    "avg_sentence_length": 18.0,
    "lexical_diversity": 0.8333,
    "reading_time_minutes": 0.1
  }
}
```

#### 单独调用各模块

```python
from textpulse import TextPulse

tp = TextPulse()

# 快速摘要
summary = tp.quick_summary(text, num_sentences=3)

# 关键词提取
keywords = tp.extract_keywords(text, top_n=10)

# 情感分析
sentiment = tp.analyze_sentiment(text)

# 可读性评分
readability = tp.score_readability(text)

# 文本统计
stats = tp.get_stats(text)

# 文本相似度
similarity = tp.compare(text1, text2)
```

#### 批量处理

```python
from textpulse import TextPulse

tp = TextPulse()

# 批量摘要
summaries = tp.summarizer.summarize([text1, text2, text3], num_sentences=3)

# 批量关键词
all_keywords = tp.keyword_extractor.extract_combined(text, top_n=10)

# 批量情感分析
sentiments = [tp.analyze_sentiment(t) for t in texts]
```

---

## 💡 设计思路与迭代规划

### 🎨 设计理念

TextPulse 的核心设计哲学是 **「轻量而不简陋」**：

- **零依赖策略** - 全部基于 Python 标准库实现，不引入任何第三方包。这意味着零安装成本、零版本冲突、零安全审计负担，适合嵌入到任何 Python 项目中。
- **中英文原生支持** - 不是简单的翻译接口，而是从分词、停用词、情感词典等层面原生支持中英文，自动检测语言类型。
- **算法优先** - TextRank 图排序、TF-IDF、PageRank 等经典 NLP 算法的纯 Python 实现，保证分析质量。
- **双接口设计** - CLI + Python API 双接口，命令行快速验证，API 深度集成。

### 🗺️ 迭代规划

| 阶段 | 内容 | 状态 |
|------|------|------|
| **v1.0** | 核心功能：摘要、关键词、可读性、情感、统计、相似度、CLI | ✅ 已完成 |
| **v1.1** | 性能优化：大规模文本处理加速、缓存机制 | 📋 计划中 |
| **v1.2** | 功能增强：命名实体识别、文本分类、主题提取 | 📋 计划中 |
| **v2.0** | 架构升级：可选 ML 后端、插件系统、Web API | 🔮 远期规划 |

---

## 📦 项目结构

```
TextPulse/
├── src/
│   └── textpulse/
│       ├── __init__.py          # 包入口，版本信息
│       └── engine.py            # 核心引擎（全部模块）
├── tests/
│   └── test_engine.py           # 单元测试
├── pyproject.toml               # 项目配置与构建
├── .gitignore                   # Git 忽略规则
└── README.md                    # 项目文档（本文件）
```

**核心模块一览（`engine.py`）：**

| 类名 | 功能 |
|------|------|
| `TextPreprocessor` | 文本预处理：清洗、分句、分词、停用词、语言检测 |
| `TextStats` | 文本统计：字符数、词数、句数、阅读时间、词汇多样性 |
| `TFIDFEngine` | TF-IDF 计算引擎 |
| `TextRankSummarizer` | TextRank 抽取式摘要 |
| `KeywordExtractor` | 多策略关键词提取 |
| `ReadabilityScorer` | 可读性评分（FRE、FKG、CLI、ARI） |
| `SentimentAnalyzer` | 规则引擎情感分析 |
| `TextComparator` | 文本相似度比较（Jaccard、余弦、LCS） |
| `BatchProcessor` | 批量处理引擎 |
| `TextPulse` | 统一 Pipeline API |

---

## 🤝 贡献指南

我们欢迎并感谢每一位贡献者！无论是提交 Bug、改进文档，还是贡献新功能，你的参与都让 TextPulse 变得更好。

### 🛠️ 参与方式

1. **Fork** 本仓库
2. 创建特性分支：`git checkout -b feature/your-feature`
3. 提交更改：`git commit -m 'feat: add your feature'`
4. 推送分支：`git push origin feature/your-feature`
5. 提交 **Pull Request**

### 📋 贡献规范

- 遵循 PEP 8 代码风格
- 为新功能编写对应的单元测试
- 保持零外部依赖的原则
- 提交信息建议使用 [Conventional Commits](https://www.conventionalcommits.org/) 格式

### 🐛 问题反馈

如果在使用过程中遇到任何问题，请通过 [GitHub Issues](https://github.com/gitstq/TextPulse/issues) 提交，我们会尽快回复。

---

## 📄 开源协议

本项目基于 [MIT License](https://opensource.org/licenses/MIT) 开源。

```
MIT License

Copyright (c) 2024 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>

---
---

<a id="繁體中文"></a>

# 🎉 TextPulse - 輕量級文本智慧分析引擎

> 📌 一行程式碼，解鎖文本智慧分析的全部能力。零外部依賴，純 Python 標準函式庫實作，原生中英文雙語支援。

**TextPulse** 是一款輕量級、零依賴的文本智慧分析引擎，提供從摘要提取、關鍵詞抽取、可讀性評分到情感分析的全方位文本處理能力。無論你是需要在後端服務中嵌入文本分析功能，還是想在命令列中快速處理文本，TextPulse 都能勝任。

```python
from textpulse import TextPulse

tp = TextPulse()
result = tp.analyze("你的文本內容")
# 一行呼叫，取得摘要、關鍵詞、情感、可讀性、統計等全部分析結果
```

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🔍 **TextRank 抽取式摘要** | 基於圖排序演算法，智慧提取核心句子，支援中英文 |
| 🏷️ **多策略關鍵詞提取** | TF-IDF / 詞頻 / 位置加權 / 組合策略，靈活切換 |
| 📊 **文本可讀性評分** | Flesch Reading Ease、Flesch-Kincaid Grade、Coleman-Liau Index、ARI 四維評估 |
| 💗 **情感分析** | 基於規則引擎，支援中英文，內建強度修飾詞與否定詞處理 |
| 📈 **文本統計** | 字元數、詞數、句數、段落數、閱讀時間、詞彙多樣性等 |
| 🔗 **文本相似度比較** | Jaccard 相似度、餘弦相似度、最長公共子序列三種演算法 |
| ⚡ **批次處理引擎** | 支援多文本批次處理，高效便捷 |
| 🛠️ **統一 Pipeline API** | `TextPulse` 類一站式呼叫所有分析能力 |
| 💻 **完整 CLI 工具** | 功能完備的命令列工具，支援檔案輸入與 JSON 輸出 |
| 🪶 **零外部依賴** | 純 Python 標準函式庫實作，安裝即用，無任何第三方依賴 |
| 🌐 **中英文原生支援** | 自動語言偵測，中英文文本開箱即用 |

---

## 🚀 快速開始

### 📦 安裝

```bash
# 從 PyPI 安裝（推薦）
pip install textpulse

# 從原始碼安裝
git clone https://github.com/gitstq/TextPulse.git
cd TextPulse
pip install .
```

> **環境要求：** Python >= 3.8，無需安裝任何額外依賴。

### 🎯 30 秒上手

**命令列方式：**

```bash
# 一鍵綜合分析
textpulse analyze "TextPulse 是一款輕量級的文本智慧分析引擎，提供摘要提取、關鍵詞抽取、可讀性評分和情感分析等全方位文本處理能力。"

# 提取摘要
textpulse summarize "這是一段很長的文本..." --sentences 3

# 提取關鍵詞
textpulse keywords "你的文本內容" --top 10 --strategy combined

# 情感分析
textpulse sentiment "這個產品真的太棒了！"

# 可讀性評分
textpulse readability "The quick brown fox jumps over the lazy dog."

# 文本統計
textpulse stats "你的文本內容"

# 文本相似度比較
textpulse compare "文本一" "文本二"

# 分析檔案並輸出 JSON
textpulse analyze-file document.txt --output result.json
```

**Python API 方式：**

```python
from textpulse import TextPulse

tp = TextPulse()

# 一鍵綜合分析
result = tp.analyze("TextPulse 是一款輕量級的文本智慧分析引擎。")
print(result)
# => {'summary': '...', 'keywords': [...], 'sentiment': {...}, 'readability': {...}, 'statistics': {...}}

# 快速摘要
summary = tp.quick_summary("這是一段很長的文本...", num_sentences=3)
print(summary)

# 關鍵詞提取
keywords = tp.extract_keywords("你的文本內容", top_n=10)
print(keywords)
# => [('關鍵詞1', 0.85), ('關鍵詞2', 0.72), ...]

# 情感分析
sentiment = tp.analyze_sentiment("這個產品真的太棒了！")
print(sentiment)
# => {'score': 0.75, 'label': 'Positive', ...}

# 可讀性評分
readability = tp.score_readability("Your text here")
print(readability)

# 文本統計
stats = tp.get_stats("你的文本內容")
print(stats)

# 文本相似度比較
similarity = tp.compare("文本一", "文本二")
print(similarity)
# => {'jaccard': 0.35, 'cosine': 0.62, 'lcs_ratio': 0.48}
```

---

## 📖 詳細使用指南

### 💻 CLI 命令列工具

TextPulse 提供了功能完備的命令列工具 `textpulse`，安裝後即可使用。

#### 綜合分析 `analyze`

對文本執行全維度分析，返回摘要、關鍵詞、情感、可讀性和統計資訊。

```bash
textpulse analyze "你的文本內容"
textpulse analyze "Your text here" --output result.json
```

#### 抽取式摘要 `summarize`

基於 TextRank 演算法提取核心句子，產生摘要。

```bash
textpulse summarize "你的長文本..." --sentences 3
textpulse summarize "Long text..." -s 5 --output summary.json
```

| 參數 | 說明 | 預設值 |
|------|------|--------|
| `--sentences`, `-s` | 摘要包含的句子數 | 3 |
| `--output`, `-o` | 輸出檔案路徑（JSON） | - |

#### 關鍵詞提取 `keywords`

支援四種提取策略，靈活應對不同場景。

```bash
# 組合策略（推薦）
textpulse keywords "你的文本" --top 10 --strategy combined

# TF-IDF 策略
textpulse keywords "你的文本" --strategy tfidf

# 詞頻策略
textpulse keywords "你的文本" --strategy frequency

# 位置加權策略
textpulse keywords "你的文本" --strategy positional
```

| 參數 | 說明 | 預設值 |
|------|------|--------|
| `--top`, `-n` | 返回的關鍵詞數量 | 10 |
| `--strategy` | 提取策略：`tfidf` / `frequency` / `positional` / `combined` | `combined` |
| `--output`, `-o` | 輸出檔案路徑（JSON） | - |

#### 情感分析 `sentiment`

基於規則引擎的情感分析，支援中英文，內建強度修飾詞和否定詞處理。

```bash
textpulse sentiment "這個產品真的太棒了！"
textpulse sentiment "This is absolutely terrible!" --output sentiment.json
```

#### 可讀性評分 `readability`

提供四種經典可讀性指標的評分。

```bash
textpulse readability "Your text here"
textpulse readability "Your text here" --output readability.json
```

返回指標：
- **Flesch Reading Ease** - 閱讀容易度（越高越易讀）
- **Flesch-Kincaid Grade** - 美國學校年級水平
- **Coleman-Liau Index** - 基於字元和句子密度
- **Automated Readability Index** - 自動可讀性指數

#### 文本統計 `stats`

取得文本的全面統計資訊。

```bash
textpulse stats "你的文本內容"
```

返回資訊包括：字元數、詞數、句數、段落數、平均詞長、平均句長、詞彙多樣性、閱讀時間等。

#### 文本相似度比較 `compare`

使用三種演算法比較兩段文本的相似度。

```bash
textpulse compare "文本一" "文本二"
```

返回指標：
- **Jaccard 相似度** - 基於詞集的交併比
- **餘弦相似度** - 基於詞頻向量的夾角餘弦
- **LCS 比率** - 基於最長公共子序列

#### 檔案分析 `analyze-file`

直接分析文本檔案，支援輸出為 JSON。

```bash
textpulse analyze-file document.txt
textpulse analyze-file document.txt --output result.json
```

### 🐍 Python API

#### 統一入口：TextPulse 類

`TextPulse` 是所有分析能力的統一入口，一行初始化即可使用全部功能。

```python
from textpulse import TextPulse

tp = TextPulse()

# 全維度綜合分析
result = tp.analyze("你的文本內容")
print(result)
```

`analyze()` 返回結果範例：

```json
{
  "summary": "TextPulse 是一款輕量級的文本智慧分析引擎。",
  "keywords": [["文本", 0.85], ["分析", 0.72], ["引擎", 0.68]],
  "sentiment": {
    "score": 0.5,
    "label": "Positive",
    "positive_count": 2.0,
    "negative_count": 0.0,
    "positive_words": ["棒"],
    "negative_words": []
  },
  "readability": {
    "language": "zh",
    "flesch_reading_ease": 78.5,
    "flesch_kincaid_grade": 5.2,
    "coleman_liau_index": 6.8,
    "automated_readability_index": 5.5,
    "readability_level": "Easy"
  },
  "statistics": {
    "language": "zh",
    "characters": 42,
    "characters_no_spaces": 42,
    "words": 18,
    "sentences": 1,
    "paragraphs": 1,
    "avg_word_length": 2.33,
    "avg_sentence_length": 18.0,
    "lexical_diversity": 0.8333,
    "reading_time_minutes": 0.1
  }
}
```

#### 單獨呼叫各模組

```python
from textpulse import TextPulse

tp = TextPulse()

# 快速摘要
summary = tp.quick_summary(text, num_sentences=3)

# 關鍵詞提取
keywords = tp.extract_keywords(text, top_n=10)

# 情感分析
sentiment = tp.analyze_sentiment(text)

# 可讀性評分
readability = tp.score_readability(text)

# 文本統計
stats = tp.get_stats(text)

# 文本相似度
similarity = tp.compare(text1, text2)
```

#### 批次處理

```python
from textpulse import TextPulse

tp = TextPulse()

# 批次摘要
summaries = tp.summarizer.summarize([text1, text2, text3], num_sentences=3)

# 批次關鍵詞
all_keywords = tp.keyword_extractor.extract_combined(text, top_n=10)

# 批次情感分析
sentiments = [tp.analyze_sentiment(t) for t in texts]
```

---

## 💡 設計思路與迭代規劃

### 🎨 設計理念

TextPulse 的核心設計哲學是 **「輕量而不簡陋」**：

- **零依賴策略** - 全部基於 Python 標準函式庫實作，不引入任何第三方套件。這意味著零安裝成本、零版本衝突、零安全審計負擔，適合嵌入到任何 Python 專案中。
- **中英文原生支援** - 不是簡單的翻譯介面，而是從分詞、停用詞、情感詞典等層面原生支援中英文，自動偵測語言類型。
- **演算法優先** - TextRank 圖排序、TF-IDF、PageRank 等經典 NLP 演算法的純 Python 實作，保證分析品質。
- **雙介面設計** - CLI + Python API 雙介面，命令列快速驗證，API 深度整合。

### 🗺️ 迭代規劃

| 階段 | 內容 | 狀態 |
|------|------|------|
| **v1.0** | 核心功能：摘要、關鍵詞、可讀性、情感、統計、相似度、CLI | ✅ 已完成 |
| **v1.1** | 效能優化：大規模文本處理加速、快取機制 | 📋 計劃中 |
| **v1.2** | 功能增強：命名實體識別、文本分類、主題提取 | 📋 計劃中 |
| **v2.0** | 架構升級：可選 ML 後端、外掛系統、Web API | 🔮 遠期規劃 |

---

## 📦 專案結構

```
TextPulse/
├── src/
│   └── textpulse/
│       ├── __init__.py          # 套件入口，版本資訊
│       └── engine.py            # 核心引擎（全部模組）
├── tests/
│   └── test_engine.py           # 單元測試
├── pyproject.toml               # 專案配置與建置
├── .gitignore                   # Git 忽略規則
└── README.md                    # 專案文件（本檔案）
```

**核心模組一覽（`engine.py`）：**

| 類別名稱 | 功能 |
|------|------|
| `TextPreprocessor` | 文本預處理：清洗、分句、分詞、停用詞、語言偵測 |
| `TextStats` | 文本統計：字元數、詞數、句數、閱讀時間、詞彙多樣性 |
| `TFIDFEngine` | TF-IDF 計算引擎 |
| `TextRankSummarizer` | TextRank 抽取式摘要 |
| `KeywordExtractor` | 多策略關鍵詞提取 |
| `ReadabilityScorer` | 可讀性評分（FRE、FKG、CLI、ARI） |
| `SentimentAnalyzer` | 規則引擎情感分析 |
| `TextComparator` | 文本相似度比較（Jaccard、餘弦、LCS） |
| `BatchProcessor` | 批次處理引擎 |
| `TextPulse` | 統一 Pipeline API |

---

## 🤝 貢獻指南

我們歡迎並感謝每一位貢獻者！無論是提交 Bug、改進文件，還是貢獻新功能，你的參與都讓 TextPulse 變得更好。

### 🛠️ 參與方式

1. **Fork** 本儲存庫
2. 建立特性分支：`git checkout -b feature/your-feature`
3. 提交變更：`git commit -m 'feat: add your feature'`
4. 推送分支：`git push origin feature/your-feature`
5. 提交 **Pull Request**

### 📋 貢獻規範

- 遵循 PEP 8 程式碼風格
- 為新功能編寫對應的單元測試
- 保持零外部依賴的原則
- 提交資訊建議使用 [Conventional Commits](https://www.conventionalcommits.org/) 格式

### 🐛 問題回報

如果在使用過程中遇到任何問題，請透過 [GitHub Issues](https://github.com/gitstq/TextPulse/issues) 提交，我們會盡快回覆。

---

## 📄 開源協議

本專案基於 [MIT License](https://opensource.org/licenses/MIT) 開源。

```
MIT License

Copyright (c) 2024 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>

---
---

<a id="english"></a>

# 🎉 TextPulse - Lightweight Text Intelligence Engine

> 📌 Unlock the full power of text intelligence with a single line of code. Zero external dependencies, pure Python standard library, native bilingual support for Chinese and English.

**TextPulse** is a lightweight, zero-dependency text intelligence engine that provides a comprehensive suite of text processing capabilities -- from extractive summarization and keyword extraction to readability scoring and sentiment analysis. Whether you need to embed text analysis into your backend service or quickly process text from the command line, TextPulse has you covered.

```python
from textpulse import TextPulse

tp = TextPulse()
result = tp.analyze("Your text content here")
# One call to get summary, keywords, sentiment, readability, statistics, and more
```

---

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🔍 **TextRank Extractive Summarization** | Graph-based ranking algorithm for intelligent sentence extraction, supports Chinese and English |
| 🏷️ **Multi-Strategy Keyword Extraction** | TF-IDF / Frequency / Positional / Combined strategies, switch flexibly |
| 📊 **Readability Scoring** | Four-dimensional assessment: Flesch Reading Ease, Flesch-Kincaid Grade, Coleman-Liau Index, ARI |
| 💗 **Sentiment Analysis** | Rule-based engine with Chinese/English support, built-in intensifier and negation handling |
| 📈 **Text Statistics** | Character count, word count, sentence count, paragraph count, reading time, lexical diversity, and more |
| 🔗 **Text Similarity Comparison** | Three algorithms: Jaccard similarity, Cosine similarity, Longest Common Subsequence |
| ⚡ **Batch Processing Engine** | Efficient batch processing for multiple texts |
| 🛠️ **Unified Pipeline API** | The `TextPulse` class provides one-stop access to all analysis capabilities |
| 💻 **Full-Featured CLI** | Complete command-line tool with file input and JSON output support |
| 🪶 **Zero External Dependencies** | Pure Python standard library, install and use immediately |
| 🌐 **Native Bilingual Support** | Automatic language detection, works out of the box for Chinese and English |

---

## 🚀 Quick Start

### 📦 Installation

```bash
# Install from PyPI (recommended)
pip install textpulse

# Install from source
git clone https://github.com/gitstq/TextPulse.git
cd TextPulse
pip install .
```

> **Requirements:** Python >= 3.8. No additional dependencies needed.

### 🎯 Up and Running in 30 Seconds

**Command Line:**

```bash
# Full analysis in one command
textpulse analyze "TextPulse is a lightweight text intelligence engine providing extractive summarization, keyword extraction, readability scoring, and sentiment analysis."

# Extract summary
textpulse summarize "Your long text goes here..." --sentences 3

# Extract keywords
textpulse keywords "Your text content" --top 10 --strategy combined

# Sentiment analysis
textpulse sentiment "I absolutely love this product!"

# Readability scoring
textpulse readability "The quick brown fox jumps over the lazy dog."

# Text statistics
textpulse stats "Your text content"

# Compare two texts
textpulse compare "Text one" "Text two"

# Analyze a file and save as JSON
textpulse analyze-file document.txt --output result.json
```

**Python API:**

```python
from textpulse import TextPulse

tp = TextPulse()

# Full analysis
result = tp.analyze("TextPulse is a lightweight text intelligence engine.")
print(result)
# => {'summary': '...', 'keywords': [...], 'sentiment': {...}, 'readability': {...}, 'statistics': {...}}

# Quick summary
summary = tp.quick_summary("Your long text goes here...", num_sentences=3)
print(summary)

# Keyword extraction
keywords = tp.extract_keywords("Your text content", top_n=10)
print(keywords)
# => [('keyword1', 0.85), ('keyword2', 0.72), ...]

# Sentiment analysis
sentiment = tp.analyze_sentiment("I absolutely love this product!")
print(sentiment)
# => {'score': 0.75, 'label': 'Positive', ...}

# Readability scoring
readability = tp.score_readability("Your text here")
print(readability)

# Text statistics
stats = tp.get_stats("Your text content")
print(stats)

# Text similarity comparison
similarity = tp.compare("Text one", "Text two")
print(similarity)
# => {'jaccard': 0.35, 'cosine': 0.62, 'lcs_ratio': 0.48}
```

---

## 📖 Detailed Usage Guide

### 💻 CLI Tool

TextPulse ships with a full-featured command-line tool `textpulse` that is ready to use after installation.

#### Full Analysis `analyze`

Run a comprehensive multi-dimensional analysis on text, returning summary, keywords, sentiment, readability, and statistics.

```bash
textpulse analyze "Your text content"
textpulse analyze "Your text here" --output result.json
```

#### Extractive Summarization `summarize`

Extract core sentences using the TextRank algorithm to generate a summary.

```bash
textpulse summarize "Your long text..." --sentences 3
textpulse summarize "Long text..." -s 5 --output summary.json
```

| Parameter | Description | Default |
|-----------|-------------|---------|
| `--sentences`, `-s` | Number of sentences in the summary | 3 |
| `--output`, `-o` | Output file path (JSON) | - |

#### Keyword Extraction `keywords`

Four extraction strategies to handle different use cases.

```bash
# Combined strategy (recommended)
textpulse keywords "Your text" --top 10 --strategy combined

# TF-IDF strategy
textpulse keywords "Your text" --strategy tfidf

# Frequency strategy
textpulse keywords "Your text" --strategy frequency

# Positional strategy
textpulse keywords "Your text" --strategy positional
```

| Parameter | Description | Default |
|-----------|-------------|---------|
| `--top`, `-n` | Number of keywords to return | 10 |
| `--strategy` | Extraction strategy: `tfidf` / `frequency` / `positional` / `combined` | `combined` |
| `--output`, `-o` | Output file path (JSON) | - |

#### Sentiment Analysis `sentiment`

Rule-based sentiment analysis with Chinese/English support, built-in intensifier and negation handling.

```bash
textpulse sentiment "I absolutely love this product!"
textpulse sentiment "This is absolutely terrible!" --output sentiment.json
```

#### Readability Scoring `readability`

Provides scores from four classic readability metrics.

```bash
textpulse readability "Your text here"
textpulse readability "Your text here" --output readability.json
```

Returned metrics:
- **Flesch Reading Ease** - Reading ease score (higher = easier to read)
- **Flesch-Kincaid Grade** - US school grade level
- **Coleman-Liau Index** - Based on character and sentence density
- **Automated Readability Index** - Automated readability index

#### Text Statistics `stats`

Get comprehensive statistics for your text.

```bash
textpulse stats "Your text content"
```

Returns: character count, word count, sentence count, paragraph count, average word length, average sentence length, lexical diversity, reading time, and more.

#### Text Similarity Comparison `compare`

Compare two texts using three different algorithms.

```bash
textpulse compare "Text one" "Text two"
```

Returned metrics:
- **Jaccard Similarity** - Intersection over union of word sets
- **Cosine Similarity** - Cosine of angle between word frequency vectors
- **LCS Ratio** - Based on Longest Common Subsequence

#### File Analysis `analyze-file`

Analyze a text file directly, with optional JSON output.

```bash
textpulse analyze-file document.txt
textpulse analyze-file document.txt --output result.json
```

### 🐍 Python API

#### Unified Entry Point: TextPulse Class

The `TextPulse` class is the unified entry point for all analysis capabilities. Initialize once and access everything.

```python
from textpulse import TextPulse

tp = TextPulse()

# Full multi-dimensional analysis
result = tp.analyze("Your text content")
print(result)
```

Example `analyze()` return value:

```json
{
  "summary": "TextPulse is a lightweight text intelligence engine.",
  "keywords": [["text", 0.85], ["analysis", 0.72], ["engine", 0.68]],
  "sentiment": {
    "score": 0.5,
    "label": "Positive",
    "positive_count": 2.0,
    "negative_count": 0.0,
    "positive_words": ["love"],
    "negative_words": []
  },
  "readability": {
    "language": "en",
    "flesch_reading_ease": 78.5,
    "flesch_kincaid_grade": 5.2,
    "coleman_liau_index": 6.8,
    "automated_readability_index": 5.5,
    "readability_level": "Easy"
  },
  "statistics": {
    "language": "en",
    "characters": 42,
    "characters_no_spaces": 35,
    "words": 8,
    "sentences": 1,
    "paragraphs": 1,
    "avg_word_length": 4.38,
    "avg_sentence_length": 8.0,
    "lexical_diversity": 0.875,
    "reading_time_minutes": 0.1
  }
}
```

#### Individual Module Calls

```python
from textpulse import TextPulse

tp = TextPulse()

# Quick summary
summary = tp.quick_summary(text, num_sentences=3)

# Keyword extraction
keywords = tp.extract_keywords(text, top_n=10)

# Sentiment analysis
sentiment = tp.analyze_sentiment(text)

# Readability scoring
readability = tp.score_readability(text)

# Text statistics
stats = tp.get_stats(text)

# Text similarity
similarity = tp.compare(text1, text2)
```

#### Batch Processing

```python
from textpulse import TextPulse

tp = TextPulse()

# Batch summarization
summaries = tp.summarizer.summarize([text1, text2, text3], num_sentences=3)

# Batch keyword extraction
all_keywords = tp.keyword_extractor.extract_combined(text, top_n=10)

# Batch sentiment analysis
sentiments = [tp.analyze_sentiment(t) for t in texts]
```

---

## 💡 Design Philosophy & Roadmap

### 🎨 Design Philosophy

The core design philosophy of TextPulse is **"Lightweight, Not Light-Weighted"**:

- **Zero-Dependency Strategy** - Built entirely on the Python standard library with no third-party packages. This means zero installation overhead, zero version conflicts, and zero security audit burden, making it ideal for embedding in any Python project.
- **Native Bilingual Support** - Not just a translation layer, but genuine native support for Chinese and English at the tokenization, stop words, and sentiment lexicon levels, with automatic language detection.
- **Algorithm-First Approach** - Pure Python implementations of classic NLP algorithms including TextRank graph ranking, TF-IDF, and PageRank, ensuring analysis quality.
- **Dual Interface Design** - Both CLI and Python API interfaces: use the command line for quick validation, and the API for deep integration.

### 🗺️ Roadmap

| Phase | Content | Status |
|-------|---------|--------|
| **v1.0** | Core features: summarization, keywords, readability, sentiment, statistics, similarity, CLI | ✅ Done |
| **v1.1** | Performance: large-scale text processing acceleration, caching mechanism | 📋 Planned |
| **v1.2** | Enhanced features: named entity recognition, text classification, topic extraction | 📋 Planned |
| **v2.0** | Architecture upgrade: optional ML backend, plugin system, Web API | 🔮 Future |

---

## 📦 Project Structure

```
TextPulse/
├── src/
│   └── textpulse/
│       ├── __init__.py          # Package entry, version info
│       └── engine.py            # Core engine (all modules)
├── tests/
│   └── test_engine.py           # Unit tests
├── pyproject.toml               # Project config & build
├── .gitignore                   # Git ignore rules
└── README.md                    # Project documentation (this file)
```

**Core Modules at a Glance (`engine.py`):**

| Class | Function |
|-------|----------|
| `TextPreprocessor` | Text preprocessing: cleaning, sentence splitting, tokenization, stop words, language detection |
| `TextStats` | Text statistics: character count, word count, sentence count, reading time, lexical diversity |
| `TFIDFEngine` | TF-IDF calculation engine |
| `TextRankSummarizer` | TextRank extractive summarization |
| `KeywordExtractor` | Multi-strategy keyword extraction |
| `ReadabilityScorer` | Readability scoring (FRE, FKG, CLI, ARI) |
| `SentimentAnalyzer` | Rule-based sentiment analysis |
| `TextComparator` | Text similarity comparison (Jaccard, Cosine, LCS) |
| `BatchProcessor` | Batch processing engine |
| `TextPulse` | Unified Pipeline API |

---

## 🤝 Contributing

We welcome and appreciate every contributor! Whether you're reporting a bug, improving documentation, or contributing a new feature, your involvement makes TextPulse better.

### 🛠️ How to Contribute

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'feat: add your feature'`
4. Push the branch: `git push origin feature/your-feature`
5. Submit a **Pull Request**

### 📋 Contribution Guidelines

- Follow PEP 8 code style
- Write unit tests for new features
- Maintain the zero external dependency principle
- Use [Conventional Commits](https://www.conventionalcommits.org/) format for commit messages

### 🐛 Bug Reports

If you encounter any issues, please submit them via [GitHub Issues](https://github.com/gitstq/TextPulse/issues) and we will respond as soon as possible.

---

## 📄 License

This project is licensed under the [MIT License](https://opensource.org/licenses/MIT).

```
MIT License

Copyright (c) 2024 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>
