#!/bin/bash
dd if=/dev/zero of=empty status=progress bs=1M; rm empty
