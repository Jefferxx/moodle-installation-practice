FROM php:8.3-apache

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y \
    git unzip zip curl \
    libpng-dev libjpeg62-turbo-dev libfreetype6-dev \
    libicu-dev libxml2-dev libzip-dev \
    libxslt1-dev libsodium-dev \
    default-mysql-client \
    && rm -rf /var/lib/apt/lists/*

RUN docker-php-ext-configure gd --with-freetype --with-jpeg

RUN docker-php-ext-install \
    mysqli pdo_mysql intl zip gd soap exif opcache xsl sodium

RUN a2enmod rewrite

# CONFIG PHP
RUN echo "memory_limit=512M" > /usr/local/etc/php/conf.d/moodle.ini \
 && echo "max_execution_time=300" >> /usr/local/etc/php/conf.d/moodle.ini \
 && echo "max_input_vars=5000" >> /usr/local/etc/php/conf.d/moodle.ini \
 && echo "post_max_size=256M" >> /usr/local/etc/php/conf.d/moodle.ini \
 && echo "upload_max_filesize=256M" >> /usr/local/etc/php/conf.d/moodle.ini

# CLAVE: Moodle moderno usa /public
RUN sed -i 's#/var/www/html#/var/www/html/public#g' /etc/apache2/sites-available/000-default.conf

RUN mkdir -p /var/www/moodledata \
 && chown -R www-data:www-data /var/www

WORKDIR /var/www/html