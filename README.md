<p align="center">
  <img src="assets/trustverify.jpg" alt="Project banner" width="100%">
</p>

# TrustVerify — File Integrity Monitoring System

**Detect unauthorized file modifications. Verify data integrity. Establish a foundation for system trust.**

TrustVerify is a Python-based File Integrity Monitoring (FIM) project designed to detect unauthorized changes to files through cryptographic hashing and baseline comparison.

The project explores how file integrity can be monitored programmatically, how SHA-256 fingerprints can establish a reference state, and how subsequent verification can identify modifications, additions, and deletions.

Rather than simply checking whether a file exists, TrustVerify examines its content and compares its cryptographic fingerprint against a previously established baseline.

The objective is to understand and implement one of the fundamental concepts behind endpoint security, system integrity monitoring, and file tampering detection.

---

## Core Security Concepts

TrustVerify is built around several fundamental cybersecurity concepts:

- **File Integrity Monitoring (FIM):** Identifying changes to files between verification sessions.
- **Cryptographic Hashing:** Using SHA-256 to generate fixed-length fingerprints of file contents.
- **Baseline Establishment:** Creating a trusted reference containing the expected state of monitored files.
- **Change Detection:** Comparing current file fingerprints against stored baseline values.
- **Filesystem Traversal:** Recursively inspecting directories and collecting file information.
- **JSON-Based Data Storage:** Persisting integrity metadata for subsequent verification.

## How It Works

TrustVerify follows a baseline-and-verification approach.

### 1. Baseline Creation

The application traverses the selected directory and identifies the files within its monitoring scope.

Each file is processed using SHA-256 to generate a unique content fingerprint.

The resulting hashes are stored in a JSON metadata file, establishing the initial reference state.

### 2. Integrity Verification

During subsequent scans, TrustVerify recalculates the SHA-256 hash of each monitored file.

The newly generated fingerprints are compared against the stored baseline.

### 3. Change Detection

The comparison process identifies differences between the current filesystem state and the established baseline.

| Detection | Description                                                         |
| --------- | ------------------------------------------------------------------- |
| Modified  | An existing file has a different SHA-256 hash.                      |
| Added     | A file exists in the current scan but not in the baseline.          |
| Deleted   | A file exists in the baseline but is missing from the current scan. |
| Unchanged | The file's current hash matches its baseline fingerprint.           |

### 4. Integrity Reporting

Detected differences provide visibility into changes that have occurred within the monitored directory.

The objective is to distinguish expected file states from unexpected modifications.

---

## Technical Implementation

TrustVerify uses Python's standard libraries to implement its core functionality.

| Technology       | Purpose                                     |
| ---------------- | ------------------------------------------- |
| Python           | Core application logic                      |
| `hashlib`        | SHA-256 cryptographic hashing               |
| `os`             | Filesystem traversal and file operations    |
| `os.walk()`      | Recursive directory enumeration             |
| `os.path.join()` | Cross-platform filesystem path construction |
| `json`           | Baseline serialization and deserialization  |

### Key Technical Components

**SHA-256 Fingerprinting**

The application uses `hashlib.sha256()` to calculate file hashes.

Instead of relying on filenames, extensions, or timestamps, TrustVerify uses file content to determine whether a file has changed.

This means that renaming a file does not inherently change its content hash, while modifying its contents produces a different fingerprint with overwhelming probability.

**Filesystem Enumeration**

Using `os.walk()`, TrustVerify recursively examines directories and processes files within the configured monitoring scope.

This provides a foundation for monitoring entire directory structures rather than manually specifying individual files.

**Baseline Serialization**

JSON is used to persist file integrity metadata between application executions.

This allows the application to compare the current filesystem state against a previously recorded baseline without having to recreate the reference state every time.

---

## Security Considerations and Limitations

An important aspect of developing security tools is understanding not only what they detect, but also where their security boundaries exist.

TrustVerify currently provides basic file integrity monitoring. However, several security considerations remain relevant.

| Security consideration | Explanation                                                                                                                |
| ---------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Baseline protection    | A locally stored, unprotected baseline could be modified by an attacker.                                                   |
| Baseline recreation    | Recreating a baseline after unauthorized changes can establish a compromised state as trusted.                             |
| Hash limitations       | SHA-256 detects content differences but does not establish who modified a file or whether the modification was authorized. |
| File renaming          | Content hashing alone does not establish file identity or detect every rename as a distinct event.                         |
| Privilege limitations  | Files inaccessible to the executing user cannot be reliably monitored.                                                     |

**Important distinction:** Cryptographic hashing provides integrity verification against a trusted reference. It does not independently guarantee authenticity or protect the reference itself.

This distinction is central to understanding how real-world integrity monitoring systems should be designed.

---

## Project Objectives

TrustVerify was developed to explore practical applications of cybersecurity concepts through implementation rather than theory alone.

The main objectives are:

- Understand how cryptographic hashing supports integrity verification.
- Implement recursive filesystem inspection using Python.
- Develop a baseline-based file comparison mechanism.
- Identify modifications, additions, and deletions.
- Understand the security implications of trusting locally stored integrity metadata.
- Explore the limitations of basic integrity monitoring and opportunities for stronger security controls.

---

## Development Roadmap

TrustVerify is an evolving project. Future development will focus on strengthening its security architecture and expanding its monitoring capabilities.

- [ ] **Baseline Authentication:** Introduce HMAC-based authentication to detect unauthorized modifications to integrity metadata.
- [ ] **Digital Signatures:** Explore asymmetric cryptography for baseline authenticity and verification.
- [ ] **Improved File Identification:** Introduce more robust file identity and rename detection.
- [ ] **Monitoring Scope:** Support configurable monitoring targets and file-type prioritization.
- [ ] **Logging and Reporting:** Implement structured security event logging and more detailed integrity reports.
- [ ] **Advanced Detection:** Explore continuous or scheduled monitoring rather than relying exclusively on manual scans.
- [ ] **Exception Handling:** Improve resilience against inaccessible files, filesystem errors, and concurrent file modifications.

---

## What This Project Demonstrates

TrustVerify demonstrates practical implementation and exploration of:

- Python programming for cybersecurity applications.
- Cryptographic hashing and integrity verification.
- Filesystem enumeration and manipulation.
- Baseline-based security monitoring.
- Structured data persistence.
- Security control limitations and threat considerations.
- Iterative security engineering and system development.

The project is an exploration of how fundamental security mechanisms can be translated into working software and how those mechanisms can be improved to address realistic attack scenarios.

---

## Repository Status

**Project:** TrustVerify
**Category:** Cybersecurity / File Integrity Monitoring
**Language:** Python
**Hashing Algorithm:** SHA-256
**Status:** Ongoing Development

---

*Built as part of a practical cybersecurity learning journey, with a focus on understanding how systems work, how they can be attacked, and how security mechanisms can be engineered to protect them.*
