# WordPress configuration

WordPress configuration covers how WordPress behaves at the application level, including `wp-config.php` constants, site and template structure, content and feed features, authentication cookies, loopback requests, importing content, and diagnosing common runtime errors.

Use this section when you need to adjust core settings outside the dashboard, customize directory paths or debugging constants, understand how features such as feeds, oEmbed, or post formats work, or troubleshoot site errors. These pages are written for site administrators, hosting providers, and developers managing WordPress installations.

Changes to `wp-config.php`, site URLs, or theme and plugin files can make a site unavailable if a setting or syntax edit fails. Review the relevant guide before making changes, and create a current backup of your files and database first.

## Choose a WordPress configuration topic

- Use [wp-config.php](https://developer.wordpress.org/advanced-administration/wordpress/wp-config/) when configuring database settings, `WP_SITEURL` / `WP_HOME`, custom content directories, debugging constants, cron behavior, or security overrides.
- Use [Editing Files](https://developer.wordpress.org/advanced-administration/wordpress/edit-files/) when deciding between the built-in Theme File Editor and Plugin File Editor or editing files offline with a text editor.
- Use [Loopbacks](https://developer.wordpress.org/advanced-administration/wordpress/loopback/) when scheduled events (WP-Cron) or built-in editor checks fail because WordPress cannot connect back to itself.
- Use [Common errors](https://developer.wordpress.org/advanced-administration/wordpress/common-errors/) when troubleshooting the White Screen of Death, `500 Internal Server Error`, database connection errors, failed upgrades, timeouts, or 404 permalink issues.

## Core configuration, files, and site structure

- [wp-config.php](https://developer.wordpress.org/advanced-administration/wordpress/wp-config/) covers core configuration constants including table prefixes, `WP_SITEURL` and `WP_HOME`, moving `wp-content`, `plugins`, `themes`, and `uploads`, `WP_DEBUG`, `WP_ENVIRONMENT_TYPE`, PHP memory limits, autosave intervals, post revisions, cron options, and update or file-editor restrictions.
- [Editing Files](https://developer.wordpress.org/advanced-administration/wordpress/edit-files/) explains how to use the built-in Theme File Editor and Plugin File Editor, the security considerations of online file editing, and how to edit files locally with a text editor.
- [Site Architecture](https://developer.wordpress.org/advanced-administration/wordpress/site-architecture/) outlines how classic WordPress templates organize modular page areas such as headers, post content, comments, sidebars, and footers.
- [CSS](https://developer.wordpress.org/advanced-administration/wordpress/css/) introduces how stylesheets work with WordPress templates, WordPress-generated CSS classes, and custom CSS styling options.

## Content, publishing, and media features

- [Post Formats](https://developer.wordpress.org/advanced-administration/wordpress/post-formats/) documents the standardized post formats (`aside`, `gallery`, `link`, `image`, `quote`, `status`, `video`, `audio`, and `chat`), enabling format support in themes with `add_theme_support()`, and styling formats conditionally.
- [Feeds](https://developer.wordpress.org/advanced-administration/wordpress/feeds/) covers built-in WordPress RDF/RSS 1.0, RSS 0.92, RSS 2.0, Atom, and comments RSS 2.0 feed endpoints, adding feed links in themes, and redirecting legacy feed URLs.
- [oEmbed](https://developer.wordpress.org/advanced-administration/wordpress/oembed/) explains how WordPress embeds external media from allowed providers, how oEmbed discovery works, and how to register or remove providers and custom handlers.
- [Update Services](https://developer.wordpress.org/advanced-administration/wordpress/update-services/) covers XML-RPC ping services notified when posts are published or updated, ping alternatives, and Multisite options.
- [Multilingual WordPress](https://developer.wordpress.org/advanced-administration/wordpress/multilingual/) compares approaches for building multilingual sites with plugins or separate WordPress installations, language negotiation methods, and criteria for choosing a solution.
- [Importing Content](https://developer.wordpress.org/advanced-administration/wordpress/import/) explains how to prepare an import and migrate content into WordPress from WordPress WXR exports, CSV/XML files, or other publishing platforms.

## Sessions, loopbacks, and troubleshooting

- [Cookies](https://developer.wordpress.org/advanced-administration/wordpress/cookies/) explains how WordPress uses authentication, user-settings, commenter, test, and login-language cookies, and why browser cookies are required to log in.
- [Loopbacks](https://developer.wordpress.org/advanced-administration/wordpress/loopback/) explains why WordPress sends loopback HTTP requests to itself for WP-Cron and file editor checks, and walks through troubleshooting steps when loopbacks fail.
- [Common errors](https://developer.wordpress.org/advanced-administration/wordpress/common-errors/) provides diagnostic steps for common failures including the White Screen of Death, `500 Internal Server Error`, database connection errors, failed upgrades, timeouts, maintenance mode locks, and permalink 404 errors.

## Related sections

- [Server configuration](https://developer.wordpress.org/advanced-administration/server/) covers web servers (Apache HTTPD and Nginx), file permissions, mail delivery, and control panels.
- [Debugging WordPress](https://developer.wordpress.org/advanced-administration/debug/debug-wordpress/) covers enabling `WP_DEBUG`, error logging, and debugging tools.
- [Backups](https://developer.wordpress.org/advanced-administration/security/backup/) covers backing up WordPress files and databases before making configuration changes.
- [Hardening WordPress](https://developer.wordpress.org/advanced-administration/security/hardening/) covers security measures for protecting files, `wp-config.php`, and administrative access.
