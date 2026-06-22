#!/bin/bash
gunicorn --workers 2 --timeout 120 --bind 0.0.0.0:50000 app:app