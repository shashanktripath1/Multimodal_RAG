Multimodal RAG – AI-Powered Policy Assistant

Project Overview

This project aims to build a Multimodal Retrieval-Augmented Generation (RAG) system that can understand and answer questions from policy documents containing text, images, diagrams, and tables.

The system retrieves relevant information from uploaded documents and generates context-based answers using an AI-powered pipeline.

Problem Statement

Traditional document search systems mainly depend on text and often fail to understand information represented through images, diagrams, and visual content.

This project addresses that limitation by combining document processing, OCR, embeddings, vector search, and AI-based question answering.

Technology Stack

Programming Language: Python

LLM Framework: LangChain

PDF Processing: PyMuPDF

Image Processing: Pillow

OCR: Tesseract

Embeddings: Sentence Transformers

Vector Database: ChromaDB

Frontend: Streamlit

Version Control: Git & GitHub

Project Architecture

Document Upload

PDF Text and Image Extraction

OCR Processing

Text Chunking

Embedding Generation

Vector Database Storage

Semantic Retrieval

Context-Based Answer Generation

User Interface

Sample Document

The project currently uses a fictional ABC Technologies Employee Leave & Attendance Policy containing:

Employee leave entitlements

Attendance rules

Work-from-home guidelines

Leave approval procedures

Tables and visual diagrams

Development Progress

Phase

Description

Status

1

Python environment and dependencies

Completed

2

Project structure and sample policy PDF

Completed

3

PDF text and image extraction

In Progress

4

OCR and multimodal processing

Pending

5

Text chunking and embeddings

Pending

6

ChromaDB vector storage

Pending

7

Semantic retrieval pipeline

Pending

8

RAG-based AI Agent

Pending

9

Streamlit application

Pending

10

Testing and accuracy improvement

Pending

Project Structure

Multimodal_RAG/
│
├── app/
│   ├── ingestion/
│   ├── retrieval/
│   ├── agent/
│   └── create_policy.py
│
├── data/
│   ├── policy/
│   └── images/
│
├── tests/
├── chroma_db/
├── requirements.txt
├── README.md
└── .gitignore

Installation

Clone the repository:

git clone https://github.com/shashanktripath1/Multimodal_RAG.git

Navigate to the project directory:

cd Multimodal_RAG

Create a virtual environment:

python -m venv .venv

Activate the environment on Windows:

.venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

Project Objective

Build a reliable document-based AI assistant capable of answering questions using information extracted from text and visual elements while minimizing unsupported or hallucinated responses.

Author

Shashank Tripathi

GitHub: https://github.com/shashanktripath1

