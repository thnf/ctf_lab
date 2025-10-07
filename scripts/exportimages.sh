#!/bin/bash
cat all_images.txt | xargs docker save | xz -T 0 -z > images.tar.xz
