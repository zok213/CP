import urllib.request
import json
import sys

def get_cf_info(handle):
    try:
        # Get user info
        url_info = f"https://codeforces.com/api/user.info?handles={handle}"
        req_info = urllib.request.Request(url_info)
        with urllib.request.urlopen(req_info) as response:
            info_data = json.loads(response.read().decode())
        
        user_info = info_data['result'][0]
        rating = user_info.get('rating', 0)
        max_rating = user_info.get('maxRating', 0)
        rank = user_info.get('rank', 'unrated')
        
        # Get user status (last 100 submissions)
        url_status = f"https://codeforces.com/api/user.status?handle={handle}&from=1&count=100"
        req_status = urllib.request.Request(url_status)
        with urllib.request.urlopen(req_status) as response:
            status_data = json.loads(response.read().decode())
        
        submissions = status_data['result']
        
        # Analyze
        ac_count = 0
        tags_solved = {}
        for sub in submissions:
            if sub.get('verdict') == 'OK':
                ac_count += 1
                for tag in sub['problem'].get('tags', []):
                    tags_solved[tag] = tags_solved.get(tag, 0) + 1
                    
        print(f"--- Codeforces Report for {handle} ---")
        print(f"Current Rating: {rating} ({rank})")
        print(f"Max Rating: {max_rating}")
        print(f"Recent ACs (last 100 subs): {ac_count}")
        print("Strongest Tags Recently:")
        sorted_tags = sorted(tags_solved.items(), key=lambda x: x[1], reverse=True)
        for tag, count in sorted_tags[:5]:
            print(f"  - {tag}: {count} ACs")
            
        print("\nNote for AI Mentor:")
        print("Cross-reference these tags with python_cp_mastery_plan.md to recommend the next daily task.")
            
    except Exception as e:
        print(f"Error fetching data from Codeforces API: {e}")

if __name__ == '__main__':
    if len(sys.argv) > 1:
        get_cf_info(sys.argv[1])
    else:
        print("Usage: python cf_analyzer.py <cf_handle>")
