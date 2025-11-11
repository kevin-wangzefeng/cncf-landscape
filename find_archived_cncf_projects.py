#!/usr/bin/env python3
"""
Script to analyze landscape.yml and find archived CNCF projects.
This script parses the YAML file and identifies projects that have:
1. crunchbase: https://www.crunchbase.com/organization/cloud-native-computing-foundation
2. project: archived

Usage:
    python3 find_archived_cncf_projects.py [landscape.yml path]

If no path is provided, defaults to ./landscape.yml
"""

import yaml
import json
import sys
from pathlib import Path


def load_landscape(file_path):
    """Load and parse the landscape YAML file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def find_archived_cncf_projects(landscape_data):
    """
    Find projects that are archived and belong to CNCF.
    
    Returns:
        list: List of dictionaries containing project information
    """
    archived_cncf_projects = []
    target_crunchbase = "https://www.crunchbase.com/organization/cloud-native-computing-foundation"
    
    # Navigate through the landscape structure
    if 'landscape' not in landscape_data:
        print("Warning: No 'landscape' key found in data")
        return archived_cncf_projects
    
    for category in landscape_data['landscape']:
        # The YAML structure has category: null, then name and subcategories at the same level
        category_name = category.get('name', 'Unknown Category')
        
        if 'subcategories' not in category:
            continue
            
        for subcategory in category['subcategories']:
            # Similarly, subcategory: null, then name and items at the same level
            subcategory_name = subcategory.get('name', 'Unknown Subcategory')
            
            if 'items' not in subcategory:
                continue
                
            for item in subcategory['items']:
                # The item structure has item: null, then the actual data at the same level
                # We can just use the dict directly since 'item' key has null value
                
                # Check if the project has both conditions
                crunchbase = item.get('crunchbase', '')
                project_status = item.get('project', '')
                
                if crunchbase == target_crunchbase and project_status == 'archived':
                    project_info = {
                        'name': item.get('name', 'Unknown'),
                        'category': category_name,
                        'subcategory': subcategory_name,
                        'homepage_url': item.get('homepage_url', ''),
                        'repo_url': item.get('repo_url', ''),
                        'description': item.get('description', ''),
                        'crunchbase': crunchbase,
                        'project': project_status,
                        'extra': item.get('extra', {})
                    }
                    archived_cncf_projects.append(project_info)
    
    return archived_cncf_projects


def print_results(projects):
    """Print the results in a readable format."""
    print(f"\n{'='*80}")
    print(f"ARCHIVED CNCF PROJECTS")
    print(f"{'='*80}\n")
    print(f"Total found: {len(projects)}\n")
    
    for idx, project in enumerate(projects, 1):
        print(f"{idx}. {project['name']}")
        print(f"   Category: {project['category']} / {project['subcategory']}")
        if project['description']:
            print(f"   Description: {project['description']}")
        if project['homepage_url']:
            print(f"   Homepage: {project['homepage_url']}")
        if project['repo_url']:
            print(f"   Repository: {project['repo_url']}")
        if project['extra']:
            # Print key extra fields
            extra = project['extra']
            if 'accepted' in extra:
                print(f"   Accepted: {extra['accepted']}")
            if 'archived' in extra:
                print(f"   Archived: {extra['archived']}")
            if 'incubating' in extra:
                print(f"   Incubating: {extra['incubating']}")
        print()


def main():
    # Determine landscape file path
    if len(sys.argv) > 1:
        landscape_file = sys.argv[1]
    else:
        landscape_file = 'landscape.yml'
    
    landscape_path = Path(landscape_file)
    if not landscape_path.exists():
        print(f"Error: File not found: {landscape_file}")
        sys.exit(1)
    
    print(f"Loading {landscape_file}...")
    landscape_data = load_landscape(landscape_file)
    
    print("Analyzing data structure...")
    print(f"Total categories: {len(landscape_data.get('landscape', []))}")
    
    print("\nSearching for archived CNCF projects...")
    archived_projects = find_archived_cncf_projects(landscape_data)
    
    print_results(archived_projects)
    
    # Save to a JSON file for reference
    output_file = 'archived_cncf_projects.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(archived_projects, f, indent=2)
    print(f"Results saved to: {output_file}")


if __name__ == '__main__':
    main()
