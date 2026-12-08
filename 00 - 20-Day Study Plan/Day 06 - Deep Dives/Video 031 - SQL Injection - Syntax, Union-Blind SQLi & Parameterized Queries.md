# Video 031: SQL Injection – Syntax, Union/Blind SQLi & Parameterized Queries

**Video Link:** [▶️ Watch Video #031 on YouTube](https://www.youtube.com/watch?v=qFUOLkEk8AQ&list=PLG49S3nxzAnl4QDVqK-hOnoqcSKEIDDuv&index=31)  
**Parent Study Day:** [[00 - 20-Day Study Plan/Day 06 - Web Application Attacks (OWASP Top 10)|Day 06: Web Application Attacks (OWASP Top 10)]]  
**CompTIA Objective:** **2.3 Explain various types of vulnerabilities (Web-Based — SQL Injection).**

---

## 🗄️ What is SQL Injection (SQLi)?

**SQL Injection (SQLi)** is a critical web application vulnerability that occurs when untrusted user input is concatenated directly into a backend **Structured Query Language (SQL)** statement without sanitization or parameterization—allowing an attacker to alter the query's logic, bypass authentication, dump entire databases, or tamper with/delete records.

```
VULNERABLE CODE (String Concatenation):
query = "SELECT * FROM users WHERE username = '" + userInput + "' AND password = '" + passInput + "';"

ATTACKER INPUT:
userInput = admin' OR '1'='1' --

RESULTING QUERY EXECUTED BY DATABASE:
SELECT * FROM users WHERE username = 'admin' OR '1'='1' --' AND password = '';
                                              ▲           ▲
                                       Always TRUE!   Comments out password check!
```

---

## 🔬 Primary SQL Injection Techniques

| SQLi Technique | How It Works | Example Payload / Indicator |
| :--- | :--- | :--- |
| **Tautology / Auth Bypass** | Injects an always-true condition (`1=1`) and SQL comment (`--` or `#`) to skip password verification. | `' OR '1'='1' --` |
| **Error-Based SQLi** | Triggers verbose database error messages that leak table names, column schemas, and database engine versions. | Entering a single quote `'` produces `You have an error in your SQL syntax near MySQL...` |
| **UNION-Based SQLi** | Appends a `UNION SELECT` clause to combine results from sensitive tables (e.g., `users`, `passwords`) directly into the web page response. | `' UNION SELECT username, password_hash FROM users --` |
| **Boolean-Based Blind SQLi** | When no errors or data appear on screen, sends true/false questions and infers database contents one character at a time from subtle page differences. | `' AND SUBSTRING(password,1,1)='a' --` |
| **Time-Based Blind SQLi** | Injects a sleep command (`WAITFOR DELAY`, `SLEEP(5)`); if the HTTP response stalls for 5 seconds, the injected condition is TRUE. | `'; IF (1=1) WAITFOR DELAY '0:0:5' --` |
| **Stacked Queries** | Uses a semicolon (`;`) to terminate the first statement and execute a second destructive command (e.g., `DROP TABLE`, creating backdoor DB admins). | `'; DROP TABLE audit_logs; --` |

---

## 🔍 Related Injection Attacks (Exam Recognition)

- **Directory Traversal (Path Traversal):** Uses dot-dot-slash (`../../../../etc/passwd` or `..\..\windows\win.ini`) in file parameters to escape the web root directory and read arbitrary OS files.
- **XML External Entity (XXE) Injection:** Exploits misconfigured XML parsers to reference external entities (`<!ENTITY xxe SYSTEM "file:///etc/passwd">`), reading local server files or triggering SSRF/DoS.
- **OS Command Injection:** Appends shell separators (`;`, `&&`, `|`) to user input passed to system shell calls (e.g., `127.0.0.1; cat /etc/shadow`).
- **LDAP Injection:** Injects LDAP filter syntax (`)(&(objectClass=*))`) to bypass directory authentication.

---

## 🛡️ Defending Against SQL Injection

> [!IMPORTANT]
> **The #1 Exam Answer for Preventing SQLi:**
> **Parameterized Queries (Prepared Statements)** — the database compiles the SQL template *first* and binds user input strictly as **literal data values**, making it structurally impossible for user input to ever execute as SQL commands.

```
SECURE CODE (Parameterized Query / Prepared Statement):
stmt = db.prepare("SELECT * FROM users WHERE username = ? AND password = ?")
stmt.execute(userInput, passInput)
// Even if userInput is "' OR '1'='1' --", the DB literally searches for a user
// whose actual name is "' OR '1'='1' --" and safely returns 0 rows!
```

### Layered Defense-in-Depth Controls:
1. **Parameterized Queries / Prepared Statements (Primary Fix):** Strictly separates SQL code from user data.
2. **Input Validation (Allowlisting):** Enforce strict expected data types, lengths, and formats (e.g., numeric IDs must contain digits only).
3. **Database Least Privilege:** Web application DB accounts should never run as `sa` or `root`; restrict to `SELECT/INSERT/UPDATE` on required tables only (no `DROP`, no `xp_cmdshell`).
4. **Web Application Firewall (WAF):** Inspects Layer 7 HTTP traffic to block common SQLi payloads (`UNION SELECT`, `' OR 1=1`) as a compensating control.
5. **Suppress Verbose Errors:** Display generic error messages to users while logging technical details securely server-side.

---

## 🎯 CompTIA SY0-701 Exam Traps & Flashcard Takeaways

1. *What is the #1 programmatic defense against SQL Injection?* **Parameterized Queries (Prepared Statements)**.
2. *What does `--` do at the end of a SQL injection string like `admin' --`?* Comments out the remainder of the SQL statement (such as the password check).
3. *What log pattern indicates a Directory Traversal attack?* Dot-dot-slash sequences like **`../../../../etc/passwd`** or **`..\..\windows\win.ini`**.
4. *What distinguishes Blind SQLi from Error-Based SQLi?* **Blind SQLi** extracts data via true/false responses or time delays when the app hides database errors and query output.
5. *What security appliance blocks SQLi payloads at Layer 7 in front of a web server?* A **Web Application Firewall (WAF)**.
