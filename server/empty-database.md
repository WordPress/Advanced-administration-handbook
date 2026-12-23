# Emptying a Database Table

Plugins that store site statistics, logs, or transient records can rapidly add large amounts of data to your database. While this is not usually a problem, it can hit hosting database size limits or slow down database exports and imports when moving a site. Emptying a table removes all rows and resets its stored data size without deleting the table structure, so the plugin can continue writing new entries.

If instead you want to remove all WordPress tables and start a fresh installation, see [Deleting All Tables for a Fresh Installation](#deleting-all-tables-for-a-fresh-installation).

[phpMyAdmin](https://developer.wordpress.org/advanced-administration/upgrade/phpmyadmin/) is commonly included in hosting control panels to manage [MariaDB](https://wordpress.org/documentation/article/wordpress-glossary/#mariadb) and [MySQL](https://wordpress.org/documentation/article/wordpress-glossary/#mysql) databases. See [Accessing phpMyAdmin](https://developer.wordpress.org/advanced-administration/security/backup/#accessing-phpmyadmin) for steps to open phpMyAdmin in common control panels.

## Back Up Your Database First {#back-up-your-database-first}

**Warning:** Emptying or deleting database tables is permanent — neither phpMyAdmin nor WP-CLI provides an undo option. Emptying the wrong table, or clearing a core WordPress table, can cause irreversible data loss or break your site. Always create and verify a full database backup before making changes so you can restore your data if anything goes wrong.

See [WordPress Backups](https://developer.wordpress.org/advanced-administration/security/backup/) and [Backing Up Your Database](https://developer.wordpress.org/advanced-administration/security/backup/database/) (including [Using phpMyAdmin](https://developer.wordpress.org/advanced-administration/security/backup/database/#using-phpmyadmin)) for instructions.

## Emptying a Table in phpMyAdmin {#emptying-a-table-in-phpmyadmin}

1. Log in to phpMyAdmin on your server.

2. From the left sidebar, select your WordPress database.

    ![Database selection on the left sidebar](https://user-images.githubusercontent.com/90067869/189547314-a8bbe78e-70b6-4533-b14e-196a5db35840.png)

3. Under the **Structure** tab, all tables in your WordPress database are listed.

    ![Table list](https://user-images.githubusercontent.com/90067869/189547350-944a1066-e81d-404b-8eca-9125161eb5d4.png)

4. In the **Action** column for the table you want to clear (for example, `wp_dstats2`), click **Empty**.

    **Note:** Your plugin table may have a different name; check the plugin’s documentation to identify the right table. Do not empty core WordPress tables (see [Database Description](https://codex.wordpress.org/Database_Description) for the list of core table names).

    ![Clicking the “Empty” button](https://user-images.githubusercontent.com/90067869/189547374-2088ff00-3c19-420d-86b7-fbcd0df6ed6d.png)

5. Review the confirmation dialog showing the `TRUNCATE` query.

    ![Confirmation dialog for TRUNCATE wp_dstats2 in phpMyAdmin](https://user-images.githubusercontent.com/90067869/189547394-d6a58758-7a2d-420c-9cd6-33de864b3078.png)

    **This is your last chance to verify that you selected the right database and table** — phpMyAdmin has no undo option once confirmed.

6. Click **OK**. phpMyAdmin empties the table’s rows while keeping the table structure intact and returns you to the database table list.

## Deleting All Tables for a Fresh Installation {#deleting-all-tables-for-a-fresh-installation}

If you want to wipe an existing WordPress database and run the WordPress installer again, you need to drop (delete) the tables rather than empty them. Unlike **Empty** (`TRUNCATE`), **Drop** (`DROP TABLE`) removes both the rows and the table definitions themselves.

**Warning:** Dropping tables permanently deletes all posts, pages, comments, users, and site settings stored in those tables. Create a [database backup](https://developer.wordpress.org/advanced-administration/security/backup/database/) first, and make sure you are modifying the intended database.

### Deleting Tables in phpMyAdmin {#deleting-tables-in-phpmyadmin}

1. Log in to phpMyAdmin and select your WordPress database from the left sidebar so the **Structure** tab displays its tables.

2. Select the tables to remove:
    - If only this WordPress site uses the database, click **Check all** below the table list.
    - If other sites or applications share the same database, select only the tables that start with your WordPress `$table_prefix` from `wp-config.php` (for example, `wp_`).

3. Open the **With selected:** dropdown menu and choose **Drop**.

4. Review the `DROP TABLE` confirmation screen carefully, verify the listed tables, and click **Yes** to permanently delete them.

### Deleting Tables with WP-CLI {#deleting-tables-with-wp-cli}

If you have shell access and [WP-CLI](https://make.wordpress.org/cli/handbook/) installed in your WordPress directory, you can remove the tables from the command line:

- Run [`wp db clean`](https://developer.wordpress.org/cli/commands/db/clean/) to drop only the tables matching `$table_prefix` in `wp-config.php` (recommended when other tables share the database).
- Run [`wp db reset`](https://developer.wordpress.org/cli/commands/db/reset/) to drop and recreate the entire database (removing all tables).

```bash
# Drop only tables matching $table_prefix in wp-config.php
wp db clean

# Or drop and recreate the entire database
wp db reset
```

Both commands prompt for confirmation before deleting data unless you pass `--yes`.

### Starting a New WordPress Installation {#starting-a-new-wordpress-installation}

Once the WordPress tables are removed:

1. If you want to reuse the same database name, credentials, and table prefix in `wp-config.php`, visit your site or `/wp-admin/install.php` in a browser to launch the [WordPress installation screen (Step 5: Run the Install Script)](https://developer.wordpress.org/advanced-administration/before-install/howto-install/#step-5-run-the-install-script) and configure a new site title and administrator account.

2. If you want to connect to a different database or change credentials or `$table_prefix`, update `wp-config.php` (or delete `wp-config.php` so WordPress prompts you to recreate it).

3. Deleting database tables does not remove themes, plugins, or uploaded media files in `wp-content/` on disk. Delete or replace those files separately if you also want a clean file directory.

