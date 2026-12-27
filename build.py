#!/usr/bin/env python3
"""Generates the static site for ocalapoolbuilder.com. Run: python3 build.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, "/workspace/pool-site-generator")
sys.path.insert(0, HERE)
from generate import build
from site_config import CONFIG

if __name__ == "__main__":
    build(CONFIG, HERE)
