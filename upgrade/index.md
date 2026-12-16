# Upgrading / Migration

Upgrading and migration cover keeping WordPress core up to date, transferring site files and databases safely, and moving a WordPress installation to a new URL, directory, or server.

Use this section when you need to plan an update, configure automatic background updates, move an existing site, or use file-transfer and database administration tools during maintenance.

Replacing core files or editing database records can make a site unavailable if a step fails. Review the relevant guide before making changes, and create a verified backup of both your files and database first.

## Choose an upgrade or migration topic

- Use [Upgrading](https://developer.wordpress.org/advanced-administration/upgrade/upgrading/) when updating WordPress core, planning multi-version upgrades, troubleshooting a failed update, or configuring automatic background updates.
- Use [Migration](https://developer.wordpress.org/advanced-administration/upgrade/migrating/) when changing a Site URL, moving WordPress to a new directory or server, or migrating existing sites into WordPress Multisite.
- Use [FTP Clients](https://developer.wordpress.org/advanced-administration/upgrade/ftp/) when choosing between a hosting control panel file manager and an SFTP, FTPS, or FTP client to manage files on your server.
- Use [Using FileZilla](https://developer.wordpress.org/advanced-administration/upgrade/ftp/filezilla/) when configuring Site Manager connections, transferring files manually, or troubleshooting connection errors in FileZilla.
- Use [phpMyAdmin](https://developer.wordpress.org/advanced-administration/upgrade/phpmyadmin/) when inspecting, backing up, or updating MariaDB or MySQL tables directly in a browser.

## Upgrading WordPress

The [Upgrading](https://developer.wordpress.org/advanced-administration/upgrade/upgrading/) guide provides extended instructions beyond the general [Updating WordPress](https://wordpress.org/documentation/article/updating-wordpress/) overview. It covers:

- One-click dashboard updates and hosting-provided tools such as WP Toolkit and WP Squared.
- A step-by-step manual upgrade checklist, multi-version upgrade guidance, and troubleshooting and rollback advice.
- Configuring automatic background updates for core, plugins, themes, and translations through `wp-config.php` constants or must-use plugin filters.

## Migrating and moving WordPress

The [Migration](https://developer.wordpress.org/advanced-administration/upgrade/migrating/) guide covers the workflows needed when your site address, folder location, or hosting server changes:

- Updating the WordPress Address and Site Address via `wp-config.php`, `functions.php`, database queries, or WP-CLI.
- Moving WordPress to a new directory on the same server or to a new server with the same or a different domain name.
- Moving WordPress Multisite installations and migrating multiple standalone sites into a Multisite network.

## File transfer and database tools

- [FTP Clients](https://developer.wordpress.org/advanced-administration/upgrade/ftp/) compares browser-based control panel file managers with standalone file transfer clients and recommends using encrypted **SFTP** or **FTPS** instead of plain FTP.
- [Using FileZilla](https://developer.wordpress.org/advanced-administration/upgrade/ftp/filezilla/) walks through setting up FileZilla Site Manager profiles, connecting to your server, and resolving common login or directory-listing errors.
- [phpMyAdmin](https://developer.wordpress.org/advanced-administration/upgrade/phpmyadmin/) explains how phpMyAdmin is used to inspect MariaDB or MySQL databases, run SQL queries, export backups, and edit database records directly when WordPress is unavailable.

## Before upgrading or migrating

Create and verify a current backup of your site files and database before updating core, moving files, or running database changes; see [Backups](https://developer.wordpress.org/advanced-administration/security/backup/).

If automated updates cannot write files, review [Changing File Permissions](https://developer.wordpress.org/advanced-administration/server/file-permissions/). When possible, test major version upgrades or migrations in a staging environment first, and check with your hosting provider if your host manages WordPress updates or server file transfers for you.
