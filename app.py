from flask import Flask, render_template, jsonify, request, session, redirect, url_for
import json
import os
import fcntl
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-here-change-in-production')

# Admin password (in production, hash this and store securely)
ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', 'chili2025')

# Data storage (in production, use a database)
DATA_FILE = 'scores.json'
CONFIG_FILE = 'config.json'

def load_scores():
    """Load scores from JSON file with thread-safe locking"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            fcntl.flock(f.fileno(), fcntl.LOCK_SH)  # Shared lock for reading
            try:
                return json.load(f)
            finally:
                fcntl.flock(f.fileno(), fcntl.LOCK_UN)
    return {}

def save_scores(scores):
    """Save scores to JSON file with thread-safe locking"""
    # Write to a temporary file first, then atomic rename
    temp_file = DATA_FILE + '.tmp'
    with open(temp_file, 'w') as f:
        fcntl.flock(f.fileno(), fcntl.LOCK_EX)  # Exclusive lock for writing
        try:
            json.dump(scores, f, indent=2)
            f.flush()
            os.fsync(f.fileno())
        finally:
            fcntl.flock(f.fileno(), fcntl.LOCK_UN)
    # Atomic rename
    os.replace(temp_file, DATA_FILE)

def load_config():
    """Load configuration from JSON file"""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    return {
        'total_teams': 12,
        'event_title': 'Chili Cookoff'
    }

def save_config(config):
    """Save configuration to JSON file"""
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=2)

@app.route('/')
def index():
    """Main page - render the React app"""
    return render_template('index.html')

@app.route('/api/scores/<judge_name>', methods=['GET'])
def get_scores(judge_name):
    """Get scores for a specific judge"""
    scores = load_scores()
    return jsonify(scores.get(judge_name, {}))

@app.route('/api/scores/<judge_name>', methods=['POST'])
def save_judge_scores(judge_name):
    """Save scores for a specific judge"""
    data = request.json
    scores = load_scores()
    scores[judge_name] = {
        'scores': data,
        'timestamp': datetime.now().isoformat()
    }
    save_scores(scores)
    return jsonify({'success': True})

@app.route('/api/leaderboard', methods=['GET'])
def get_leaderboard():
    """Get aggregated leaderboard across all judges"""
    scores = load_scores()
    
    # Aggregate scores by team
    team_totals = {}
    for judge_name, judge_data in scores.items():
        judge_scores = judge_data.get('scores', {})
        for team, team_scores in judge_scores.items():
            if team not in team_totals:
                team_totals[team] = {
                    'total': 0,
                    'count': 0,
                    'judges': []
                }
            
            # Calculate team total
            categories = [
                {'name': 'Flavor', 'weight': 2},
                {'name': 'Texture', 'weight': 1},
                {'name': 'Aroma', 'weight': 1},
                {'name': 'Appearance', 'weight': 1},
                {'name': 'Originality', 'weight': 1}
            ]
            
            team_total = 0
            for cat in categories:
                score = float(team_scores.get(cat['name'], 0))
                team_total += score * cat['weight']
            
            team_totals[team]['total'] += team_total
            team_totals[team]['count'] += 1
            team_totals[team]['judges'].append(judge_name)
    
    # Calculate averages and create leaderboard
    leaderboard = []
    for team, data in team_totals.items():
        avg_score = data['total'] / data['count'] if data['count'] > 0 else 0
        leaderboard.append({
            'team': int(team),
            'average_score': round(avg_score, 2),
            'total_score': round(data['total'], 2),
            'judge_count': data['count'],
            'judges': data['judges']
        })
    
    # Sort by average score
    leaderboard.sort(key=lambda x: x['average_score'], reverse=True)
    
    return jsonify(leaderboard)

@app.route('/api/all-judges', methods=['GET'])
def get_all_judges():
    """Get list of all judges who have submitted scores"""
    scores = load_scores()
    judges = []
    for judge_name, judge_data in scores.items():
        judges.append({
            'name': judge_name,
            'timestamp': judge_data.get('timestamp'),
            'teams_scored': len(judge_data.get('scores', {}))
        })
    return jsonify(judges)

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    """Admin login page"""
    if request.method == 'POST':
        password = request.json.get('password')
        if password == ADMIN_PASSWORD:
            session['admin_authenticated'] = True
            return jsonify({'success': True})
        return jsonify({'success': False, 'error': 'Invalid password'}), 401
    return render_template('admin_login.html')

@app.route('/admin')
def admin():
    """Admin page to view all scores"""
    if not session.get('admin_authenticated'):
        return redirect(url_for('admin_login'))
    return render_template('admin.html')

@app.route('/admin/logout')
def admin_logout():
    """Logout from admin"""
    session.pop('admin_authenticated', None)
    return redirect(url_for('admin_login'))

@app.route('/api/admin/judges/<judge_name>', methods=['DELETE'])
def delete_judge(judge_name):
    """Delete a judge and their scores (admin only)"""
    if not session.get('admin_authenticated'):
        return jsonify({'success': False, 'error': 'Unauthorized'}), 401

    scores = load_scores()
    if judge_name in scores:
        del scores[judge_name]
        save_scores(scores)
        return jsonify({'success': True})
    return jsonify({'success': False, 'error': 'Judge not found'}), 404

@app.route('/api/admin/judges/<judge_name>/scores', methods=['GET'])
def get_judge_scores_admin(judge_name):
    """Get detailed scores for a specific judge (admin only)"""
    if not session.get('admin_authenticated'):
        return jsonify({'success': False, 'error': 'Unauthorized'}), 401

    scores = load_scores()
    if judge_name in scores:
        return jsonify(scores[judge_name])
    return jsonify({'success': False, 'error': 'Judge not found'}), 404

@app.route('/api/admin/judges/<judge_name>/scores', methods=['PUT'])
def update_judge_scores_admin(judge_name):
    """Update scores for a specific judge (admin only)"""
    if not session.get('admin_authenticated'):
        return jsonify({'success': False, 'error': 'Unauthorized'}), 401

    data = request.json
    scores = load_scores()
    if judge_name in scores:
        scores[judge_name]['scores'] = data.get('scores', scores[judge_name]['scores'])
        scores[judge_name]['timestamp'] = datetime.now().isoformat()
        save_scores(scores)
        return jsonify({'success': True})
    return jsonify({'success': False, 'error': 'Judge not found'}), 404

@app.route('/api/config', methods=['GET'])
def get_config():
    """Get configuration"""
    config = load_config()
    return jsonify(config)

@app.route('/api/admin/config', methods=['PUT'])
def update_config():
    """Update configuration (admin only)"""
    if not session.get('admin_authenticated'):
        return jsonify({'success': False, 'error': 'Unauthorized'}), 401

    data = request.json
    config = load_config()
    if 'total_teams' in data:
        config['total_teams'] = int(data['total_teams'])
    if 'event_title' in data:
        config['event_title'] = data['event_title']
    save_config(config)
    return jsonify({'success': True, 'config': config})

@app.route('/api/admin/reset-scores', methods=['POST'])
def reset_scores():
    """Reset all scores (admin only)"""
    if not session.get('admin_authenticated'):
        return jsonify({'success': False, 'error': 'Unauthorized'}), 401

    save_scores({})
    return jsonify({'success': True})

if __name__ == '__main__':
    # Get port from environment variable (Render uses PORT)
    port = int(os.environ.get('PORT', 5000))
    # Disable debug in production
    debug = os.environ.get('FLASK_ENV') == 'development'
    app.run(debug=debug, host='0.0.0.0', port=port)