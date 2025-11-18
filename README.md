# Ethereum Signature Automation Tool

A simple tool that automates signing a predefined message or voting payload on Ethereum using a wallet private key and a contract ABI.

This tool is designed for users who want to automatically generate and send signatures for voting systems, DAO polls, or on-chain verification flows.
https://trustlessness.eth.limo/
Софт для подписи манифеста, колличество кошельков не ограниченно.
Перед использование вставить прокси proxyes.txt private_keys.txt и приватные ключи(обязательно эдентичное колличество)
Далее зайти в settings.py и вписать значения, обязательно! в COUNT_ACCOUNT вписать число идентичное колличеству приватных ключей
Перейти в файл main.py и нажать запуск...
---

## ✨ Features
- Automatic message construction from ABI  
- Signs using a local private key (no MetaMask or browser required)  
- Compatible with any EVM network  
- Works with any contract ABI and function signature  
- Lightweight, minimal, easy to modify  

---

## 📦 Requirements
- Python 3.10+  
- `web3` library  
- Valid RPC URL  
- Contract ABI  
- Your wallet’s private key  
login:password@ip:port (HTTP)
---

## 🔧 Installation
```bash
pip install -r requirements.txt

---
[Ethereum.org](https://ethereum.org)