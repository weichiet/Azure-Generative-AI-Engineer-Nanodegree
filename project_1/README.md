# 💬 Chat With Your Data

## 🚀 Project Overview

Imagine you're a data analyst at a fast-paced investment firm. Every quarter, you're handed a stack of 10-Q financial documents—each one hundreds of pages long—and you're expected to extract key insights that will inform critical investment decisions. The clock is ticking, and the pressure is on.

What if you had an AI-powered assistant that could cut through the noise and instantly surface the information you need? That’s exactly what this project aims to deliver.

**Chat With Your Data** is a conversational AI application that allows users to interact with complex financial documents using natural language. Leveraging the power of **Azure OpenAI Services** and **Retrieval-Augmented Generation (RAG)**, this tool transforms dense 10-Q reports into an accessible, insightful dialogue.

---

## 🧠 Key Technologies & Concepts

- **Azure OpenAI (GPT-4 & ADA)**
- **Retrieval-Augmented Generation (RAG)**
- **Azure AI Search**
- **Azure Blob Storage**
- **Prompt Engineering**
- **Vector Embedding Search**

---

## 📚 What You’ll Learn / Demonstrate

- Deploy and configure LLMs using Azure OpenAI Services
- Use embeddings and vector search to implement RAG
- Integrate Azure AI Search with document storage
- Engineer effective prompts for financial document analysis
- Build and test a working chatbot interface for document interaction

---

## 🔧 Setup Instructions

### 1. Azure Environment Setup

#### ✅ Create a Resource Group
- Go to the [Azure Portal](https://portal.azure.com)
- Navigate to "Resource groups" → "Create a resource"
- Fill in the details, choose a region, and click "Review + create"

#### ✅ Azure Blob Storage
- Create a Storage Account
- Add a Container
- Upload 10-Q financial documents (from the [SEC EDGAR database](https://www.sec.gov/edgar.shtml))

#### ✅ Azure AI Search
- Create "Azure AI Search" resource using the "Basic" pricing tier

#### ✅ Azure OpenAI Service
- Create the service and access it via [Azure OpenAI Studio](https://oai.azure.com)

---

### 2. Model Deployment

#### 🤖 GPT-4
- Deploy the latest GPT-4 model
- Set a custom deployment name (e.g., `gpt-4o`) and configure token limits

#### 🔍 ADA (Embeddings)
- Deploy `text-embedding-ada-002` for vector search
- Confirm both models are listed under “Deployments”

---

### 3. Implement RAG

#### 🔗 Connect Services
- In Azure OpenAI Studio:
  - Go to “Chat” → “Add your data”
  - Link GPT-4 to Blob Storage and AI Search
  - Use the ADA model for embedding-based search

#### 🧾 Index Financial Documents
- Ensure successful vector indexing for full functionality

---

### 4. Prompt Engineering

Create and test prompts to extract specific information:
- 📊 **Financial Performance** – Revenue, profits, KPIs
- 🏢 **Business Operations** – Strategy changes, major events
- ⚠️ **Risk Factors** – Disclosed potential risks
- 🗣 **Management Discussion** – Leadership’s analysis & challenges

---

### 5. Deliverables for Submission

- ✅ Working chatbot interface (screenshot)
- ✅ Screenshot of GPT-4 configuration
- ✅ Screenshot of a sample prompt + response
- ✅ File with 5 tested prompts (`.txt`, `.md`, `.pdf`, etc.)
- ✅ Documentation clearly outlining your approach and results

---

## 📌 Summary

By completing this project, you demonstrate practical expertise in:
- Building LLM-based applications using Azure services
- Working with real-world financial data
- Engineering domain-specific prompts
- Applying retrieval-based techniques to enhance chatbot performance

This project reflects your capability to build intelligent, scalable solutions for real-world data analysis challenges using cutting-edge AI tools.

Sure! Here's a clean and professional section you can append to your README that points to your deliverables folder:

---

## 📁 Project Deliverables

All project deliverables—including screenshots, prompt files, and documentation—can be found in the [`/deliverables`](./deliverables) folder.

This includes:
- ✅ System configuration screenshots
- ✅ Working chatbot interface
- ✅ Prompt examples and responses
- ✅ Tested prompt file
- ✅ Supporting documentation

