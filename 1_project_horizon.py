#!/usr/bin/env python3
"""
Find the user_id of the person who commented "project horizon" on posts 
from exactly 5 distinct authors.
"""

import json
from collections import defaultdict

def find_user_with_exact_author_count(jsonl_file, target_phrase, target_author_count):
    """
    Parse JSONL file and find user who commented target_phrase on posts 
    from exactly target_author_count distinct authors.
    
    Args:
        jsonl_file: Path to the JSONL file
        target_phrase: The exact comment text to search for
        target_author_count: The exact number of distinct authors
    
    Returns:
        user_id of the matching user, or None if not found
    """
    # Dictionary to track which authors each user commented on
    # user_id -> set of author_ids
    user_to_authors = defaultdict(set)
    
    # Parse the JSONL file
    with open(jsonl_file, 'r') as f:
        for line in f:
            post = json.loads(line)
            author_id = post['author_id']
            
            # Check each comment in this post
            for comment in post.get('comments', []):
                if comment['text'] == target_phrase:
                    user_id = comment['user_id']
                    user_to_authors[user_id].add(author_id)
    # Find users who commented on exactly target_author_count distinct authors
    matching_users = []
    for user_id, author_set in user_to_authors.items():
        if len(author_set) == target_author_count:
            matching_users.append(user_id)
            print(f"User {user_id} commented '{target_phrase}' on posts from {len(author_set)} distinct authors")
            print(f"  Authors: {sorted(author_set)}")
    
    if len(matching_users) == 0:
        print(f"No user found who commented '{target_phrase}' on exactly {target_author_count} authors")
        return None
    elif len(matching_users) == 1:
        print(f"\nAnswer: {matching_users[0]}")
        return matching_users[0]
    else:
        print(f"\nMultiple users found: {matching_users}")
        return matching_users

if __name__ == "__main__":
    result = find_user_with_exact_author_count(
        'social_media_scrape.jsonl',
        'project horizon',
        5
    )
