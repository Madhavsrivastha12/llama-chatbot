# 🚀 Llama Chatbot using WasmEdge (Local LLM Deployment)

## 📌 Introduction

This project demonstrates how to deploy a **local Large Language Model (LLM)** using **Llama 3.1** with the **WasmEdge runtime** in a **Windows Subsystem for Linux (WSL)** environment.

Unlike traditional AI systems that rely on cloud infrastructure, this project focuses on executing AI models **locally**, ensuring:

* 🔒 Data privacy
* 💰 Cost efficiency
* ⚡ Offline capability

The system supports multiple interaction methods including:

* Command Line Interface (CLI)
* OpenAI-compatible REST API
* Web-based chatbot UI

It also enables public access using **ngrok**, making it a complete end-to-end AI deployment solution.

---

## 🎯 Objectives

The main objectives of this project are:

* To understand **local LLM deployment**
* To run **Llama 3.1 GGUF model** using WasmEdge
* To build a **CLI-based chatbot interface**
* To implement an **OpenAI-compatible API server**
* To develop a **web-based chatbot UI**
* To expose the application using **ngrok**

---

## ✨ Key Features

* ✅ Fully local AI execution (no cloud dependency)
* ✅ CLI-based chatbot interaction
* ✅ REST API (OpenAI-compatible)
* ✅ User-friendly web interface
* ✅ Public access via ngrok
* ✅ CPU-based execution (no GPU required)

---

## 🛠️ Tech Stack

| Component     | Technology            |
| ------------- | --------------------- |
| Runtime       | WasmEdge              |
| Model         | Llama 3.1 (GGUF)      |
| Environment   | WSL (Ubuntu)          |
| CLI Interface | llama-chat.wasm       |
| API Server    | llama-api-server.wasm |
| UI            | Chatbot UI            |
| Tunneling     | ngrok                 |

---

## 💻 System Requirements

* Windows 10 / Windows 11
* WSL2 with Ubuntu
* Minimum 8 GB RAM
* Stable internet connection
* Terminal access
* CPU-based processing

---

## 🏗️ Project Architecture

```
User Input
   ↓
CLI / Web UI
   ↓
API Server (llama-api-server.wasm)
   ↓
Llama 3.1 Model
   ↓
Response Output
```

---

## ⚙️ Setup & Installation

### 1️⃣ Install WSL

```bash
wsl --install
```

---

### 2️⃣ Install WasmEdge

```bash
curl -sSf https://raw.githubusercontent.com/WasmEdge/WasmEdge/master/utils/install.sh | bash
```

---

### 3️⃣ Add Llama Model

Download the **Llama 3.1 GGUF model** and place it in the project directory.

---

### 4️⃣ Run CLI Chatbot

```bash
wasmedge run llama-chat.wasm
```

---

### 5️⃣ Start API Server

```bash
wasmedge run llama-api-server.wasm
```

---

### 6️⃣ Launch Web UI

Connect UI to:

```
http://localhost:8080
```

---

### 7️⃣ Expose with ngrok

```bash
ngrok http 8080
```

---

## 📸 Screenshots

### 🔹 CLI Interaction

![CLI](screenshots/cli.png)

### 🔹 API Response

![API](screenshots/api.png)

### 🔹 Web Chatbot UI

![UI](screenshots/ui.png)

### 🔹 Public Access via ngrok

![ngrok](screenshots/ngrok.png)

---

## 📄 Documentation

Detailed project documentation:
👉 `docs/project-documentation.pdf`

---

## 📊 Results and Discussion

The project successfully demonstrates a complete **local LLM deployment pipeline**.

* CLI provides quick testing interface
* API enables integration with applications
* Web UI improves usability
* ngrok enables remote access

The system performs efficiently even in CPU-based environments.

---

## ✅ Advantages

* No dependency on cloud services
* Improved data privacy
* Cost-effective solution
* Easy deployment
* Multi-interface support

---

## ⚠️ Limitations

* Slower compared to GPU systems
* Requires sufficient RAM
* Limited scalability

---

## 🔮 Future Scope

* GPU acceleration
* Enhanced UI/UX
* Advanced AI features
* Real-world deployment

---

## 🏁 Conclusion

This project demonstrates how to build and deploy a **local AI chatbot using Llama 3.1 and WasmEdge**.

It provides a complete workflow from model execution to public deployment, making it a **privacy-focused and cost-efficient AI solution**.

---

## 👨‍💻 Author

**Madhav Srivathsa**
B.Tech CSE (Data Science)
Aspiring AI/ML Engineer

---

⭐ If you like this project, give it a star!

