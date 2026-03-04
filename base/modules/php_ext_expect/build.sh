apk add --no-cache expect expect-dev tcl-dev autoconf g++ make \
    && ln -s `find /usr/lib -name 'libexpect[0-9]*'` /usr/lib/libexpect.so \
    && TCL_VERSION=`ls /usr/bin/tclsh*.*|sed 's%/usr/bin/tclsh%%'` pecl install expect \
    && docker-php-ext-enable expect \
    && apk del autoconf g++ make tcl-dev
