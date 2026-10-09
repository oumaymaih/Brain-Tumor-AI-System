# Brain Tumor Detection & Medical Report Generation

AI-powered system for brain tumor classification, segmentation, and intelligent medical report generation from MRI scans using Deep Learning, Computer Vision, and Retrieval-Augmented Generation (RAG).

---

# Overview

This project combines multiple AI modules to assist radiologists and healthcare professionals in analyzing brain MRI scans.

The system performs:

* Brain tumor classification
* Tumor segmentation
* MRI analysis visualization
* AI-generated medical reports
* Context-aware recommendations using RAG + LLMs

---

# Application Preview

## MRI Analysis Interface

<p align="center">
  <img src="screenshots/app-dashboard1.png" width="100%" alt="Application Interface"/>
</p>

<p align="center">
  <img src="screenshots/app-dashboard2.png" width="100%" alt="Application Interface"/>
</p>

Features showcased:

* MRI scan upload
* Tumor analysis
* Structured medical findings
* AI recommendations
* PDF report generation

---

# System Architecture

## Global Architecture

<p align="center">
  <img src="screenshots/system-architecture.png" width="100%" alt="System Architecture"/>
</p>

The architecture is composed of:

* Frontend application
* AI backend pipeline
* RAG knowledge module
* LLM-based medical report generation
* Supporting infrastructure services

---

# AI Pipeline

The backend pipeline follows these stages:

1. MRI upload
2. Tumor classification
3. Tumor segmentation
4. Results aggregation and analysis
5. Extraction of essential medical findings
6. Prompt engineering
7. RAG retrieval
8. LLM report generation
9. Structured medical output

---

# Classification Module

## Classification Architecture

<p align="center">
  <img src="screenshots/classification-model.png" width="80%" alt="Classification Architecture"/>
</p>

### Goal

Predict the tumor category from MRI scans.

### Supported Classes

* Glioma
* Meningioma
* Pituitary Tumor
* No Tumor

### Approach

* Transfer Learning
* Fine-tuning pretrained CNN models
* MRI preprocessing & augmentation
* Validation-based model selection

---

# Segmentation Module

## Segmentation Architecture

<p align="center">
  <img src="screenshots/segmentation-model.png" width="80%" alt="Segmentation Architecture"/>
</p>

### Goal

Precisely localize tumor regions inside MRI images.

### Features

* Pixel-wise tumor localization
* Segmentation mask generation
* Visualization overlay support

### Approach

* U-Net based architecture
* Fine-tuned segmentation models
* Medical image preprocessing

---

# Analysis & Aggregation Module

## Goal

Aggregate and analyze the outputs of the classification and segmentation modules to produce a unified representation of the MRI analysis.

This module acts as an intermediate processing layer between the AI prediction modules and the RAG-based medical report generation pipeline.

### Responsibilities

* Aggregate classification predictions and tumor segmentation results
* Analyze the combined outputs to extract relevant findings
* Structure the essential information required for medical report generation
* Provide a unified data representation for downstream processing
* Transfer the relevant analysis results to the RAG & LLM module

### Processing Pipeline

1. Receive classification predictions, including the predicted tumor category.
2. Receive segmentation outputs, including tumor localization masks.
3. Aggregate the outputs from both AI modules.
4. Analyze the combined results to derive relevant findings.
5. Structure the essential information into a unified data contract.
6. Pass the structured analysis data to the RAG & LLM module for contextual medical report generation.

### Role in the System

The Analysis & Aggregation Module connects the classification and segmentation components to the medical report generation pipeline.

By consolidating their outputs into a consistent data structure, it ensures that the downstream RAG & LLM module receives the relevant information needed to generate structured medical reports.

---

# RAG & LLM Module

## RAG Architecture

<p align="center">
  <img src="screenshots/rag-system.png" width="85%" alt="RAG Architecture"/>
</p>

### Goal

Generate contextual and medically structured reports.

### Pipeline

1. Receive structured findings from the Analysis & Aggregation Module
2. Build medical prompt from the analysis results
3. Retrieve relevant medical context
4. Generate enriched report using Llama 3

### RAG Features

* Hybrid Retrieval
* FAISS vector database
* Medical metadata enrichment
* Prompt engineering pipeline

---

# Medical Report Generation

The generated report contains:

* Findings
* Impression
* Recommendations

Example:

> “Findings are compatible with a gliomatous lesion.”

---

# Datasets

The project uses BRISC 2025 datasets for:

* Brain tumor classification
* Brain tumor segmentation

Tumor categories include:

* Glioma
* Meningioma
* Pituitary
* No Tumor

---

# Tech Stack

## AI & Machine Learning

* Python
* PyTorch / TensorFlow
* OpenCV
* NumPy
* Scikit-learn

## LLM & RAG

* Llama 3
* LangChain
* FAISS

## Backend

* FastAPI
* REST APIs

## Frontend

* React
* TypeScript
* Tailwind CSS

---

# Project Structure

```bash
TumorAI_System/
└── backend
    ├── core/
    ├── data/
    ├── models/
    ├── pipelines/
    ├── preprocessing/
    ├── services/
    ├── tests/
    ├── utils/
    │
    ├── api.py
    ├── .gitignore
    ├── main.py
    ├── README.md
    └── requirements.txt
└── frontend
    ├── node_modules/
    ├── public/
    ├── src/
    ├── .gitignore
    ├── eslint.config.js
    ├── index.html
    ├── package-lock.json
    ├── package.json
    ├── README.md
    └── vite.config.js
```

---

# Disclaimer

This repository currently contains the backend and AI pipeline components of the project.

The frontend application has already been developed and tested locally, but it will be added progressively in future updates to keep the repository lightweight and focused on the AI system architecture.

Some screenshots and visual demonstrations are already included to showcase the complete application workflow.
