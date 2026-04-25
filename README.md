## 🧩 Crossword Solver

A small tool that automatically fetches and solves the daily crossword puzzle.

The program retrieves the crossword data directly from the puzzle API and formats it into a readable grid.
You can either load today's crossword automatically or provide a specific crossword API request.

## ✨ Features

### 📅 Get today's crossword automatically

### 🔗 Load crossword from an API request

### 🧱 Formats crossword into a clean grid

### ⚡ Fast JSON parsing

### 🧰 Works locally without browser automation


## 📦 How It Works

The crossword website loads puzzle data through a JSON API request.
This project simply:

Requests the crossword JSON

Parses the puzzle structure

Builds the crossword grid

Displays the puzzle in a clean format

## 🚀 Usage
Option 1 — Automatically Load Today's Crossword

Run the program and choose y for today's crossword:

python crossword.py

Option 2 — Use an API Request for a certain puzzel

If you already captured the API request (for example using Charles Proxy, browser DevTools, or another proxy), you can find the date in the request. 
u can find it by inspecting the browsers api's when entering the [website]([url](https://xword.co.il/)).

Example request:

```https://firebasestorage.googleapis.com/v0/b/firebase-crosswords-heb.appspot.com/o/crosswords%2Fhe%2Fdaily%2F2018%2F12%2F19.json ```
or

``` https://firebasestorage.googleapis.com/v0/b/firebase-crosswords-heb.appspot.com/o/crosswords%2Fhe%2Fdaily%2F2018%2F12%2F19.json?alt=media&token=07daaf72-81a9-4ab2-a982-ca4802b72b7d ```

Run:

``` python crossword.py ```

choose n for today's crossword, and enter dates from the request:
crosswords%2Fhe%2Fdaily%2F2018%2F12%2F19.json

## 🛠 Requirements

Python 3.10+

requests

Install dependencies:

``` pip install requests ```

## ⚠️ Disclaimer

This project is intended for educational purposes only to demonstrate:

API inspection

JSON parsing

programmatic grid generation

Please respect the terms of service of the crossword provider.

### 📜 License
MIT
