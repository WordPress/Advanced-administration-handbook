# Performance / Optimization

Performance and optimization cover how to make a WordPress site load faster and handle traffic reliably through caching, site and database tuning, and PHP configuration.

Use this section when you want to reduce server load, configure browser, object, or server-level caching, optimize assets and database tables, or adjust PHP limits for WordPress. These pages are written for site administrators, hosting providers, and developers managing server or configuration settings.

Changes to caching, database options, or `php.ini` settings can affect site availability or dynamic features such as logged-in sessions and checkout flows. Review the relevant guide before applying changes, and create a current backup first.

## Choose a performance topic

- Use [Cache](https://developer.wordpress.org/advanced-administration/performance/cache/) when configuring caching plugins, browser cache headers, persistent object caching, or server-level opcode and reverse-proxy caches.
- Use [Optimization](https://developer.wordpress.org/advanced-administration/performance/optimization/) when evaluating hosting factors, minimizing plugins and media overhead, tuning database tables and autoloaded options, or offloading static assets with a CDN.
- Use [PHP Optimization](https://developer.wordpress.org/advanced-administration/performance/php/) when reviewing PHP version compatibility, tuning `php.ini` timeouts, memory limits, and upload sizes, or replacing default `wp-cron.php` page-load triggers.

## Caching

The [Cache](https://developer.wordpress.org/advanced-administration/performance/cache/) guide introduces the main caching layers used to speed up WordPress and reduce database and PHP work:

- **Caching plugins**: Static page caching tools that serve pre-built pages instead of executing PHP and database queries on every visit.
- **Browser caching**: HTTP `Cache-Control`, `Expires`, and `ETag` headers that let visitors' browsers reuse static assets and respond with `304` checks.
- **Object caching**: Persistent key-value caches such as Redis or Memcached that store frequently accessed options and query data in memory.
- **Server caching**: PHP opcode caches such as OPcache and reverse proxies such as Varnish configured at the web server or hosting layer.

## Site and server optimization

The [Optimization](https://developer.wordpress.org/advanced-administration/performance/optimization/) guide provides a broad checklist for improving speed across hosting tiers and WordPress components:

- Evaluating hosting bottlenecks, server distance, and benchmarking tools across shared, managed, VPS, and multi-server setups.
- Reducing plugin overhead, compressing and sizing images, and keeping autoloaded options in `wp_options` small.
- Tuning DNS, [web server](https://developer.wordpress.org/advanced-administration/server/web-server/) compression, InnoDB database tables, post revisions, and content offloading through a Content Delivery Network (CDN).

## PHP configuration

The [PHP Optimization](https://developer.wordpress.org/advanced-administration/performance/php/) guide explains how PHP versions and runtime limits affect WordPress performance and stability:

- Keeping PHP on a supported, actively maintained release; check [PHP Compatibility and WordPress Versions](https://make.wordpress.org/core/handbook/references/php-compatibility-and-wordpress-versions/) before upgrading.
- Tuning `max_execution_time`, `max_input_time`, `memory_limit`, `upload_max_filesize`, and `post_max_size` in `php.ini`, alongside `WP_MEMORY_LIMIT` and `WP_MAX_MEMORY_LIMIT` in [`wp-config.php`](https://developer.wordpress.org/advanced-administration/wordpress/wp-config/).
- Evaluating `DISABLE_WP_CRON` with a system scheduler when default `wp-cron.php` checks add unwanted page-load overhead.

## Before changing performance settings

Create and verify a current backup of your files and database before modifying caching layers, database tables, or PHP settings; see [Backups](https://developer.wordpress.org/advanced-administration/security/backup/).

If your site runs on managed hosting, check your provider's documentation or [control panel](https://developer.wordpress.org/advanced-administration/server/control-panel/) before installing extra caching plugins or altering PHP limits, because many hosts manage page caching, object caching, and server timeouts at the platform level. Test major configuration changes in a staging environment first when possible.
