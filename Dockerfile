FROM php:8.3-apache

ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=America/Guayaquil

RUN apt-get update && apt-get install -y \
    git curl unzip zip \
    libzip-dev libpng-dev libjpeg62-turbo-dev libfreetype6-dev \
    libicu-dev libxml2-dev libxslt1-dev libsodium-dev \
    default-mysql-client ca-certificates nano procps \
    && rm -rf /var/lib/apt/lists/*

RUN docker-php-ext-configure gd --with-freetype --with-jpeg

RUN docker-php-ext-install -j$(nproc) \
    mysqli pdo_mysql intl zip gd soap exif opcache xsl sodium

RUN a2enmod rewrite headers expires

RUN { \
    echo "memory_limit=512M"; \
    echo "max_execution_time=300"; \
    echo "max_input_time=300"; \
    echo "max_input_vars=5000"; \
    echo "post_max_size=256M"; \
    echo "upload_max_filesize=256M"; \
    echo "date.timezone=${TZ}"; \
  } > /usr/local/etc/php/conf.d/moodle.ini

# Apache debe apuntar a /public
RUN sed -i 's#DocumentRoot /var/www/html#DocumentRoot /var/www/html/public#' /etc/apache2/sites-available/000-default.conf

RUN { \
    echo '<Directory /var/www/html/public>'; \
    echo '    AllowOverride All'; \
    echo '    Require all granted'; \
    echo '</Directory>'; \
  } > /etc/apache2/conf-available/moodle-public.conf \
  && a2enconf moodle-public

RUN mkdir -p /var/www/moodledata \
    && chown -R www-data:www-data /var/www/moodledata /var/www/html

WORKDIR /var/www/html

EXPOSE 80