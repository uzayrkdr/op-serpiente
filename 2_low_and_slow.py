#!/usr/bin/env python3
"""
Analyze firewall logs to find IP address with exactly 14 failed login attempts
followed immediately by 1 successful login, all within a 3.5-second window.
"""

import csv
from datetime import datetime, timedelta
from collections import defaultdict

def parse_timestamp(ts_str):
    """Parse timestamp string to datetime object."""
    return datetime.strptime(ts_str, '%Y-%m-%d %H:%M:%S.%f')

def analyze_firewall_logs(csv_file):
    """
    Find IP with exactly 14 failed logins followed by 1 success within 3.5 seconds.
    
    Args:
        csv_file: Path to the firewall logs CSV file
    
    Returns:
        IP address matching the pattern, or None
    """
    # Group events by IP address
    ip_events = defaultdict(list)
    
    # Read all events
    with open(csv_file, 'r') as f:
        reader = csv.reader(f)
        next(reader)  # Skip header row
        for row in reader:
            timestamp = parse_timestamp(row[0])
            ip_address = row[1]
            event_type = row[2]
            
            ip_events[ip_address].append({
                'timestamp': timestamp,
                'type': event_type
            })
    
    # Sort events by timestamp for each IP
    for ip in ip_events:
        ip_events[ip].sort(key=lambda x: x['timestamp'])
    
    # Check each IP for the pattern
    matching_ips = []
    
    for ip, events in ip_events.items():
        # Need at least 15 events to have the pattern
        if len(events) < 15:
            continue
            
        # Look for pattern: 14 consecutive FAILs followed by 1 SUCCESS
        # This checks consecutive events from THIS IP (already sorted by time)
        for i in range(len(events) - 14):  # Sliding window through events
            # Check if we have exactly 14 FAILED followed by exactly 1 SUCCESS
            pattern_match = True
            
            # Check first 14 events are all FAILED
            for j in range(14):
                if events[i + j]['type'] != 'LOGIN_FAILED':
                    pattern_match = False
                    break
            
            # Check 15th event is SUCCESS
            if pattern_match:
                if events[i + 14]['type'] != 'LOGIN_SUCCESS':
                    pattern_match = False
            
            if pattern_match:
                # Check time window (3.5 seconds from first FAILED to SUCCESS)
                first_timestamp = events[i]['timestamp']
                last_timestamp = events[i + 14]['timestamp']
                time_diff = (last_timestamp - first_timestamp).total_seconds()
                
                if time_diff <= 3.5:
                    print(f"\n✓ Found matching pattern for IP: {ip}")
                    print(f"  Starting at event index {i+1} of {len(events)} total events for this IP")
                    print(f"  First event: {events[i]['timestamp']} - LOGIN_FAILED")
                    print(f"  Last event:  {events[i + 14]['timestamp']} - LOGIN_SUCCESS")
                    print(f"  Time window: {time_diff:.3f} seconds")
                    print(f"  Pattern: 14 FAILED → 1 SUCCESS")
                    
                    # Show all 15 events
                    print(f"\n  All events in sequence:")
                    for k in range(15):
                        event = events[i + k]
                        print(f"    {k+1:2d}. {event['timestamp']} - {event['type']}")
                    
                    matching_ips.append(ip)
                    break  # Found pattern for this IP, move to next IP
    
    if len(matching_ips) == 0:
        print("No IP address found matching the pattern.")
        return None
    elif len(matching_ips) == 1:
        print(f"\n{'='*60}")
        print(f"ANSWER: {matching_ips[0]}")
        print(f"{'='*60}")
        return matching_ips[0]
    else:
        print(f"\nMultiple IPs found: {matching_ips}")
        return matching_ips

if __name__ == "__main__":
    result = analyze_firewall_logs('firewall_logs.csv')
