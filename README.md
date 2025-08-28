# Cryptography Scripts Collection

A comprehensive collection of cryptographic algorithms, cryptanalysis tools, and number theory implementations developed for cryptography coursework. This repository contains implementations of classical ciphers, modern encryption algorithms, and mathematical techniques used in cryptographic analysis.

## Repository Structure

The repository is organized into two main directories:

- **`src1/`** - Classical cryptography and cryptanalysis implementations
- **`src2/`** - Number theory and advanced cryptographic algorithms

## Implemented Algorithms

### Classical Cryptography & Cryptanalysis (`src1/`)

#### ASK1 - Vigenère Cipher Cryptanalysis

- **Kasiski Examination** (`kasiski.py`) - Determines key length by finding repeated patterns
- **Frequency Analysis** (`fre_analysis.py`) - Statistical analysis for key recovery
- **Automated Attack** (`main.py`) - Complete Vigenère cipher breaking system

#### ASK2 - Custom Cipher Implementation

- Bitwise encryption/decryption using XOR and circular shifts
- 16-bit message encoding with custom transformation functions

#### ASK4 - One-Time Pad (OTP)

- **Perfect Secrecy Implementation** (`OTP.py`)
- Random key generation and XOR-based encryption
- Demonstration of information-theoretic security

#### ASK5 - Polynomial Factorization

- Factorization of polynomials of the form `x^d - 1`
- Applications in finite field cryptography

#### ASK6 - Linear Feedback Shift Register (LFSR)

- **Stream Cipher Implementation** (`lfsr.py`)
- Keystream generation with configurable feedback polynomials
- Text encoding/decoding with 5-bit alphabet mapping
- Seed recovery and cryptanalysis tools

#### ASK8 - RC4 Stream Cipher

- Full RC4 implementation with key scheduling algorithm (KSA)
- Pseudo-random generation algorithm (PRGA)
- 5-bit character encoding for custom alphabet

#### ASK9 - AES Block Cipher Modes

- **ECB Mode** (`ECB.py`) - Electronic Codebook implementation
- **CBC Mode** (`CBC.py`) - Cipher Block Chaining with IV
- Uses Python's `cryptography` library for AES primitives

#### ASK10 - Statistical Analysis

- Advanced frequency analysis techniques
- Pattern recognition in ciphertext

### Number Theory & Advanced Cryptography (`src2/`)

#### ASK1 - Diffie-Hellman Key Exchange

- Modular exponentiation implementation
- Shared secret key generation
- Demonstration of discrete logarithm problem

#### ASK2 - Extended Euclidean Algorithm

- GCD computation and Bézout coefficients
- Applications in modular arithmetic

#### ASK7 - Carmichael Numbers

- **Generation Algorithm** (`CarmichaelGenerator.py`)
- **Primality Testing** (`CarmichaelCheck.py`)
- Analysis of composite numbers that satisfy Fermat's Little Theorem

#### ASK8 - Miller-Rabin Primality Test

- Probabilistic primality testing algorithm
- Strong pseudoprime detection

#### ASK9 - Quadratic Residues

- Legendre symbol computation
- Applications in cryptographic protocols

#### ASK10 - Lehman's Factorization Algorithm

- **Integer Factorization** (`lehman.py`)
- Efficient factorization for semiprimes
- Time-limited execution with early termination

#### ASK11 - Pollard's Rho Algorithm

- **Factorization Method** (`Pollard.py`)
- Cycle detection for finding non-trivial factors
- Implementation for large composite numbers

#### ASK12 - RSA Cryptosystem

- Complete RSA implementation with key generation
- Message encryption and decryption
- Factorization attacks on small moduli

#### ASK13 - Digital Signatures

- RSA signature scheme implementation
- Message authentication and non-repudiation

#### ASK14 - Elliptic Curve Cryptography

- Point operations on elliptic curves
- Applications in modern cryptographic systems

## Key Features

### Cryptanalysis Tools

- **Automated Vigenère breaking** with Kasiski examination and frequency analysis
- **LFSR seed recovery** algorithms
- **Statistical analysis** for pattern detection in ciphertext

### Mathematical Foundations

- **Modular arithmetic** implementations
- **Prime number generation** and testing
- **Integer factorization** algorithms (Lehman, Pollard's Rho)

### Modern Cryptography

- **AES implementation** in multiple modes (ECB, CBC)
- **RSA cryptosystem** with key generation and attacks
- **Stream ciphers** (RC4, LFSR-based)

## Educational Value

This repository demonstrates:

- **Classical cipher cryptanalysis** techniques
- **Implementation of fundamental cryptographic primitives**
- **Mathematical foundations** underlying modern cryptography
- **Security analysis** and attack methodologies
- **Number-theoretic algorithms** used in public-key cryptography

## Academic Context

These implementations were developed as part of university-level cryptography coursework, covering both theoretical foundations and practical applications of cryptographic systems. The code serves as educational material for understanding how cryptographic algorithms work internally and how they can be analyzed or attacked.
