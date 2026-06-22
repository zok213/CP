import subprocess
import sys
import datetime

def run_git_command(command):
    try:
        result = subprocess.run(command, check=True, text=True, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Git command failed: {e.cmd}")
        print(f"Error output: {e.stderr}")
        return None

def auto_commit(platform, problem_id, topic, result="AC"):
    # 1. Check if git is initialized
    git_status = run_git_command("git status")
    if git_status is None:
        print("Initializing git repository...")
        run_git_command("git init")
    
    # 2. Add all changes
    print("Staging files...")
    run_git_command("git add .")
    
    # 3. Create descriptive commit message
    date_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    commit_msg = f"[{result}] {platform}-{problem_id}: {topic} | {date_str}"
    
    print(f"Committing with message: '{commit_msg}'")
    commit_result = run_git_command(f'git commit -m "{commit_msg}"')
    
    if commit_result is not None:
        print("Commit successful! GitHub graph updated.")
        print("Note: To push to remote, run 'git push'.")
    else:
        print("Nothing to commit or commit failed. (Maybe no changes were made?)")

if __name__ == '__main__':
    if len(sys.argv) < 4:
        print("Usage: python auto_commit.py <Platform> <Problem_ID> <Topic> [Result]")
        print("Example: python auto_commit.py CF 1234A Prefix_Sum AC")
    else:
        platform = sys.argv[1]
        prob_id = sys.argv[2]
        topic = sys.argv[3]
        result = sys.argv[4] if len(sys.argv) > 4 else "AC"
        auto_commit(platform, prob_id, topic, result)
