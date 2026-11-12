# CompTIA Security+ Ports & Protocols Master Reference

| Port Number | Protocol Name | Transport | Purpose & Security Context | Insecure Alternative |
| :--- | :--- | :--- | :--- | :--- |
| **20, 21** | **FTP** (File Transfer Protocol) | TCP | Cleartext file transfer; sends credentials in plaintext. | Replace with **SFTP** or **FTPS** |
| **22** | **SSH / SFTP** | TCP | Secure Shell for encrypted terminal access; SFTP for encrypted file transfer via SSH. | Replaces Telnet & FTP |
| **23** | **Telnet** | TCP | Insecure cleartext terminal emulation. | Replace with **SSH** |
| **25** | **SMTP** (Simple Mail Transfer Protocol) | TCP | Transferring email between mail servers (MTAs). | Use SMTPS (465/587) |
| **49** | **TACACS+** | TCP | Cisco centralized AAA protocol; **encrypts entire payload**. | RADIUS (UDP 1812/1813) |
| **53** | **DNS / DNSSEC** | TCP/UDP | Domain name resolution. DNSSEC adds cryptographic signature verification. | Standard unauthenticated DNS |
| **67, 68** | **DHCP** | UDP | Dynamic Host Configuration (67 server, 68 client). Protected via DHCP Snooping. | Rogue DHCP risk |
| **69** | **TFTP** (Trivial FTP) | UDP | Lightweight, unauthenticated, unencrypted file transfer (router boot images). | Secure FTP |
| **80** | **HTTP** | TCP | Cleartext web communication. | Replace with **HTTPS** |
| **88** | **Kerberos** | TCP/UDP | Network authentication protocol in Active Directory using symmetric key tickets. | NTLM |
| **110** | **POP3** | TCP | Cleartext email retrieval. | Replace with **POP3S (995)** |
| **123** | **NTP** (Network Time Protocol) | UDP | Clock synchronization across network devices (essential for Kerberos and log correlation). | Insecure time sources |
| **137-139**| **NetBIOS** | UDP/TCP | Legacy Windows name resolution and session management. | Disable on modern nets |
| **143** | **IMAP** | TCP | Cleartext email retrieval and server management. | Replace with **IMAPS (993)** |
| **161, 162**| **SNMP / SNMPv3** | UDP | Network monitoring (161 queries, 162 traps). **SNMPv3 adds encryption and auth**. | SNMPv1, SNMPv2c |
| **389** | **LDAP** | TCP/UDP | Cleartext directory queries. | Replace with **LDAPS (636)** |
| **443** | **HTTPS** | TCP | Secure HTTP encrypted via TLS 1.2 / TLS 1.3. | HTTP (80) |
| **445** | **SMB** (Server Message Block) | TCP | Windows file sharing and IPC. Highly targeted by exploits (EternalBlue/WannaCry). | SMBv1 |
| **465 / 587**| **SMTPS / Message Submission** | TCP | Secure email transmission using TLS. | SMTP (25) |
| **636** | **LDAPS** (LDAP over TLS) | TCP | Encrypted Active Directory / directory service lookups. | LDAP (389) |
| **993** | **IMAPS** (IMAP over TLS) | TCP | Encrypted email mailbox synchronization. | IMAP (143) |
| **995** | **POP3S** (POP3 over TLS) | TCP | Encrypted email retrieval. | POP3 (110) |
| **1433** | **Microsoft SQL Server** | TCP | Default MS SQL database communication port. | Cleartext DB access |
| **1521** | **Oracle Database** | TCP | Default Oracle database listener port. | Cleartext DB access |
| **1812, 1813**| **RADIUS** | UDP | Centralized AAA standard (1812 Authentication, 1813 Accounting). Encrypts password only. | Legacy PAP |
| **3306** | **MySQL Database** | TCP | Default MySQL and MariaDB listener port. | Cleartext DB access |
| **3389** | **RDP** (Remote Desktop Protocol) | TCP/UDP | Microsoft remote desktop graphical management. | VNC (insecure) |
| **5060, 5061**| **SIP / SIPS** | TCP/UDP | Session Initiation Protocol for VoIP signaling (5060 cleartext, 5061 TLS). | Cleartext SIP |
| **6514** | **Syslog over TLS** | TCP | Secure encrypted transmission of system log events. | Syslog over UDP 514 |
