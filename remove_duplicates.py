#!/usr/bin/env python3
"""
Script to remove duplicate strings from old files that have been moved to new organized files.
"""

import os
import re
import xml.etree.ElementTree as ET

def get_string_names_from_file(filepath):
    """Extract all string names from an XML file."""
    names = set()
    try:
        tree = ET.parse(filepath)
        root = tree.getroot()
        for elem in root:
            if elem.tag in ('string', 'plurals', 'string-array'):
                name = elem.get('name')
                if name:
                    names.add(name)
    except:
        pass
    return names

def remove_strings_from_file(filepath, names_to_remove):
    """Remove specific string elements from an XML file."""
    try:
        tree = ET.parse(filepath)
        root = tree.getroot()
        
        removed = 0
        for elem in list(root):
            if elem.tag in ('string', 'plurals', 'string-array'):
                name = elem.get('name')
                if name in names_to_remove:
                    root.remove(elem)
                    removed += 1
        
        if removed > 0:
            # Write back with proper formatting
            ET.indent(tree, space="    ")
            tree.write(filepath, encoding='utf-8', xml_declaration=True)
            print(f"  Removed {removed} strings from {filepath}")
        return removed
    except Exception as e:
        print(f"Error processing {filepath}: {e}")
        return 0

def main():
    # Get all string names from new organized files (in default values folder)
    new_files = [
        'strings_accounts.xml',
        'strings_playlist.xml',
        'strings_library.xml',
        'strings_home.xml',
        'strings_queue.xml',
        'strings_equalizer.xml',
        'strings_stats.xml',
        'strings_appearance.xml',
        'strings_playback.xml',
        'strings_backup.xml',
        'strings_developer.xml',
        'strings_components.xml',
        'strings_smart_mix.xml',
        'strings_search.xml',
        'strings_setup.xml',
        'strings_error.xml',
        'strings_about.xml',
        'strings_format.xml',
        'strings_audio_quality.xml',
        'strings_navigation.xml',
        'strings_refresh.xml',
    ]
    
    new_string_names = set()
    for fname in new_files:
        filepath = f'/data/home/MaterialMusic/app/src/main/res/values/{fname}'
        names = get_string_names_from_file(filepath)
        new_string_names.update(names)
        print(f"New file {fname}: {len(names)} strings")
    
    print(f"\nTotal new strings: {len(new_string_names)}")
    
    # Old files that may have duplicates (original files that existed before reorganization)
    old_files = [
        'strings.xml',
        'strings_settings.xml',
        'strings_screens.xml',
        'strings_chrome.xml',
        'strings_lyrics_display.xml',
        'plurals.xml',
        'strings_about.xml',
    ]
    
    # Process each language folder
    lang_folders = [
        'values',
        'values-ar', 'values-cs', 'values-de', 'values-es', 'values-fr',
        'values-in', 'values-it', 'values-ko', 'values-nb', 'values-pt-rBR',
        'values-ru', 'values-sk', 'values-tr', 'values-vi', 'values-zh-rCN'
    ]
    
    total_removed = 0
    for lang in lang_folders:
        print(f"\nProcessing {lang}...")
        for old_file in old_files:
            filepath = f'/data/home/MaterialMusic/app/src/main/res/{lang}/{old_file}'
            if os.path.exists(filepath):
                old_names = get_string_names_from_file(filepath)
                duplicates = old_names & new_string_names
                if duplicates:
                    removed = remove_strings_from_file(filepath, duplicates)
                    total_removed += removed
    
    print(f"\nTotal strings removed: {total_removed}")

if __name__ == '__main__':
    main()