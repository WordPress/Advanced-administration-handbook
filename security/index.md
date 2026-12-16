# Security

The goal of this section is to inform users who manage a WordPress site about general security best practices both in terms of environment-level items, such as file permissions, and application-level items, such as authentication and backups, so they have a stronger foundation for security than running WordPress with default settings alone.

**The most important thing to do for WordPress security is to keep WordPress itself and all installed plugins and themes up to date. It is also encouraged for users to choose themes and plugins that are actively receiving updates.**

WordPress is committed to providing a secure experience for users. Information about WordPress's official stance on security and a general discussion about WordPress's overall aims for security can be found on [WordPress.org's Security page](https://wordpress.org/about/security/).

This section builds on the [Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/) guide in this handbook.

Keeping any system, not just WordPress, secure is continuous work. Good security requires careful planning, monitoring, and periodic maintenance.

Security largely consists of reducing risk and planning for recovery. Most security plans focus on minimizing the risk of unauthorized access only, but risk can never be successfully reduced to zero. As long as there is some risk, you must plan for recovery so that if something were to happen, user sites are not completely lost and can be quickly restored to normal operation.

Security is also about more than WordPress. It is also about making sure your hosting environment is secure and your personal online practices and behaviors keep you safe. Good security depends on the technology in use and the people using the technology. Obsolete or out-of-date technology can have bugs or vulnerabilities that can put your WordPress website at risk. People's bad online practices can also put your WordPress website at risk. It is important to make sure that not only do you keep the technology you use up to date and maintained, but also that users and staff follow security best practices when using the Internet and interacting with your hosting platform or WordPress sites.

## Choose a security topic

- Use [Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/) when reviewing core, file permission, database privilege, `wp-config.php`, and file-editing defenses.
- Use [Brute Force Attack](https://developer.wordpress.org/advanced-administration/security/brute-force/) or [Multi-Factor Authentication](https://developer.wordpress.org/advanced-administration/security/mfa/) when protecting logins against automated password-guessing attacks.
- Use [HTTPS](https://developer.wordpress.org/advanced-administration/security/https/) when encrypting traffic and enforcing HTTPS logins and administration access.
- Use [Backups](https://developer.wordpress.org/advanced-administration/security/backup/) when planning full-site backups of both your database and files before upgrades or server changes.

## Authentication and access control

- [Your password](https://developer.wordpress.org/advanced-administration/security/logging-in/) covers accessing `wp-login.php`, WordPress login cookies, troubleshooting login cookie or redirect issues, and resetting passwords via standard recovery, WP-CLI, phpMyAdmin, or the MySQL command line.
- [Multi-Factor Authentication](https://developer.wordpress.org/advanced-administration/security/mfa/) explains two-step authentication concepts, benefits and drawbacks, and plugin options for adding a second verification factor to logins.
- [Application Passwords](https://developer.wordpress.org/advanced-administration/security/application-passwords/) covers creating, rotating, and revoking per-application credentials in `wp-admin` or with WP-CLI for programmatic access (such as the WordPress REST API) without sharing your primary password.
- [Brute Force Attack](https://developer.wordpress.org/advanced-administration/security/brute-force/) covers WordPress-level protections (strong passwords, 2FA, passkeys, limiting login attempts, and XML-RPC considerations) alongside server or proxy rate limiting and host or CDN WAF controls.

## Backups and recovery

- [Backups](https://developer.wordpress.org/advanced-administration/security/backup/) explains why both database and file backups are needed, the recommended backup and restore order, phpMyAdmin access, and automated backup options.
- [Backing Up Your Database](https://developer.wordpress.org/advanced-administration/security/backup/database/) walks through exporting and restoring the WordPress database using cPanel, phpMyAdmin, MySQL/MariaDB commands, or GUI tools.
- [Backing Up Your WordPress Files](https://developer.wordpress.org/advanced-administration/security/backup/files/) explains how to back up WordPress core files, themes, plugins, uploads, and `wp-config.php` alongside database exports.

## Encryption, hardening, and error handling

- [HTTPS](https://developer.wordpress.org/advanced-administration/security/https/) covers enforcing HTTPS logins and administration access, reverse-proxy `HTTPS` configuration, virtual host setup, verification, and limitations.
- [Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/) provides in-depth guidance on risk reduction across updates, file permissions, database privileges, securing `wp-admin`, `wp-includes`, and `wp-config.php`, disabling file editing, and file-change monitoring.
- [Display Errors](https://developer.wordpress.org/advanced-administration/security/hardening/display-errors/) explains why the PHP `display_errors` directive should remain disabled on production sites and how to configure it safely.

## Monitoring

- [Monitoring](https://developer.wordpress.org/advanced-administration/security/monitoring/) outlines uptime monitoring, server and slow-log performance monitoring, and performance profiling to spot issues early.

## Responsible Disclosure

Responsible disclosure means the following: if you encounter a security breach (or a weak spot) concerning the WordPress core software, we would like to hear about this as soon as possible. The WordPress community takes security bugs seriously. We appreciate your efforts to responsibly disclose your findings, and will make every effort to acknowledge your contributions.

To report a security issue in WordPress, please visit the [WordPress HackerOne](https://hackerone.com/wordpress) program and file a ticket there. You can also review the [WordPress Security FAQ](https://make.wordpress.org/core/handbook/testing/reporting-security-vulnerabilities/) for reporting guidelines.

If you encounter security issues or insecure recommendations in this handbook's documentation, please open an issue in the [Advanced Administration Handbook GitHub repository](https://github.com/WordPress/Advanced-administration-handbook/issues/).

