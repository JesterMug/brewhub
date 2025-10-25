<div align="center">

<a href="https://jestermug.github.io/brewhub/"><img src="docs/hero.jpg" alt="BrewHub home page - open the live demo" width="100%"></a>

# BrewHub

**An online coffee store with a complete admin back office, built with CakePHP 5.**

<a href="https://jestermug.github.io/brewhub/"><img src="docs/buttons/live-demo.svg" alt="Open live demo" height="48"></a>&nbsp;
<a href="https://jestermug.github.io/brewhub/shop.html"><img src="docs/buttons/shop.svg" alt="Storefront" height="48"></a>&nbsp;
<a href="https://jestermug.github.io/brewhub/dashboard.html"><img src="docs/buttons/admin.svg" alt="Admin dashboard" height="48"></a>

<sub>The live demo is a read-only snapshot with fictional products, customers and orders. Admin pages are open without signing in.</sub>

</div>

---

## Overview

BrewHub sells specialty coffee and merchandise online. Customers browse the catalogue, pick a size, check out with Stripe and track their orders. Staff run the business from an admin dashboard: products and stock, orders and pre-orders, customer enquiries, user accounts and the text and images on the home page.

## Features

### Storefront
- **Catalogue** of coffee and merchandise with category filters and search.
- **Product pages** with an image gallery and size variants, each with its own price and stock level.
- **Cart and checkout** with saved delivery addresses and payment through Stripe Checkout.
- **Pre-orders** for out-of-stock items, kept separate from regular orders.
- **Customer accounts** with profile, address book, order history and email password reset.
- **Contact form** that emails both the customer and the store.
- **Featured product** on the home page, chosen by staff from the product list.

### Admin
- **Dashboard** with new enquiries, this month's revenue, and product, order, user and pre-order counts.
- **Products** with coffee details (origin, roast, process, brew method, certifications), variants, multiple images and a PDF stock report.
- **Orders and pre-orders** with shipping status updates and automatic stock deductions.
- **Inventory log** of every stock movement.
- **Users and roles**: customer, admin and superuser.
- **Enquiries inbox** with reply tracking.
- **Content blocks** to edit home page copy and images without code (superuser only).

## Tech stack

| Area | Technology |
| --- | --- |
| Backend | PHP 8.1+, CakePHP 5.2 |
| Database | MySQL 8 or MariaDB 10.6+ via the CakePHP ORM and Migrations |
| Auth | cakephp/authentication |
| Payments | Stripe Checkout and webhooks (stripe/stripe-php) |
| CMS | ugie-cake/cakephp-content-blocks |
| PDF | dompdf |
| Frontend | Bootstrap 5 (store), SB Admin 2 (admin), vanilla JS, DataTables |
| Quality | PHPUnit, PHP_CodeSniffer (CakePHP standard); PHPStan and Psalm configs included |

## Getting started

### Requirements
- PHP 8.1 or newer with the `intl`, `mbstring`, `pdo_mysql` and `gd` extensions
- Composer
- MySQL 8 or MariaDB 10.6+

### 1. Install
```bash
git clone https://github.com/JesterMug/brewhub.git
cd brewhub
composer install
```
`composer install` creates `config/app_local.php` and a security salt for you.

### 2. Configure
Edit `config/app_local.php`:
- **Database:** set `Datasources.default` (host, username, password, database), or set a `DATABASE_URL` such as `mysql://user:pass@localhost/brewhub`.
- **Stripe:** add your keys:
  ```php
  'Stripe' => [
      'secret_key' => 'sk_test_...',
      'webhook_secret' => 'whsec_...',
  ],
  ```
- **Email:** configure `EmailTransport` (or `EMAIL_TRANSPORT_DEFAULT_URL`) for password resets and contact form mail.

### 3. Create the database
```bash
bin/cake migrations migrate
bin/cake migrations seed --seed ContentBlocksSeed
```

### 4. (Optional) Load the demo catalogue
The `demo/` folder holds the same fictional catalogue, customers and orders used by the live demo. Choose a password for the demo accounts, then:
```bash
HASH=$(php -r 'echo password_hash("choose-a-password", PASSWORD_DEFAULT);')
{ echo "SET @demo_hash = '$HASH';"; cat demo/seed.sql; } | mysql -u root -p brewhub
cp demo/img/products/* webroot/img/products/
```
Sign in as `owner@brewhub.example` (superuser) or `admin@brewhub.example` (admin) with that password.

### 5. Run
```bash
bin/cake server
```
Open http://localhost:8765. For production, point your web server's document root at `webroot/` and make `tmp/` and `logs/` writable.

## Live demo

Every push to `main` rebuilds the demo with GitHub Actions ([`.github/workflows/pages.yml`](.github/workflows/pages.yml)):
1. Start PHP and MariaDB, run the migrations and load `demo/seed.sql`.
2. Sign in as the demo superuser and save every storefront and admin page as static HTML (`demo/build-static.sh`).
3. Rewrite links for GitHub Pages, disable forms and publish (`demo/postprocess.py`).

To change the demo catalogue, edit `demo/generate.py` and run `python3 demo/generate.py`.

## Project structure

```
src/
  Controller/        Storefront (Shop, Profile, Auth) and admin controllers
  Model/Table/       ORM tables: associations, validation, finders
  Model/Entity/      Entities
  Mailer/            Contact and order mailers
templates/
  Pages/             Home page and admin dashboard
  Shop/ Profile/     Storefront pages
  layout/            frontend.php (store), default.php (admin)
config/
  Migrations/        Database schema
  Seeds/             Content block defaults
webroot/             Public assets: css/, js/, img/, vendor/
demo/                Demo data, artwork and static-site build scripts
tests/               PHPUnit tests
```

## Development

```bash
composer test        # PHPUnit
composer cs-check    # coding standard
composer cs-fix      # auto-fix coding standard issues
```
PHPStan (`phpstan.neon`) and Psalm (`psalm.xml`) are configured; install them globally or with Composer to run static analysis.

## Team

Built as a five-person team project.

[Redacted] · [Redacted] · [Redacted] · [Redacted] · [Redacted]
