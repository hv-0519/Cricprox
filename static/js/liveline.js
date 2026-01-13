// ============================================================================
// FILE: static/js/liveline.js
// ============================================================================

/**
 * LiveLine WebSocket Client
 * ==========================
 * Real-time cricket score updates
 */

class LiveLineClient {
    constructor(matchId) {
        this.matchId = matchId;
        this.socket = null;
        this.connected = false;
        
        this.init();
    }
    
    init() {
        // Connect to WebSocket
        this.socket = io('http://localhost:5000', {
            transports: ['websocket'],
            upgrade: false
        });
        
        this.setupEventHandlers();
        this.subscribe();
    }
    
    setupEventHandlers() {
        this.socket.on('connect', () => {
            console.log('✅ Connected to LiveLine');
            this.connected = true;
            this.updateConnectionStatus('connected');
        });
        
        this.socket.on('disconnect', () => {
            console.log('❌ Disconnected from LiveLine');
            this.connected = false;
            this.updateConnectionStatus('disconnected');
        });
        
        this.socket.on('score_update', (data) => {
            console.log('🏏 Score Update:', data);
            this.updateScore(data);
        });
        
        this.socket.on('wicket', (data) => {
            console.log('🎯 WICKET!', data);
            this.handleWicket(data);
        });
        
        this.socket.on('analytics_update', (data) => {
            console.log('📊 Analytics:', data);
            this.updateAnalytics(data);
        });
    }
    
    subscribe() {
        if (this.connected) {
            this.socket.emit('subscribe_match', {
                match_id: this.matchId
            });
        }
    }
    
    updateConnectionStatus(status) {
        const indicator = document.getElementById('connection-indicator');
        if (indicator) {
            indicator.className = status === 'connected' ? 'text-success' : 'text-danger';
            indicator.innerHTML = status === 'connected' ? 
                '<i class="fas fa-circle"></i> Live' : 
                '<i class="fas fa-circle"></i> Disconnected';
        }
    }
    
    updateScore(data) {
        // Update score display
        const scoreEl = document.getElementById('current-score');
        if (scoreEl) {
            scoreEl.textContent = `${data.score}/${data.wickets}`;
            
            // Animate on boundary
            if (data.last_ball.runs >= 4) {
                scoreEl.classList.add('score-pulse');
                setTimeout(() => scoreEl.classList.remove('score-pulse'), 1000);
            }
        }
        
        // Update overs
        const oversEl = document.getElementById('current-overs');
        if (oversEl) {
            oversEl.textContent = `(${data.overs} overs)`;
        }
        
        // Add to commentary
        this.addCommentary(data.last_ball);
    }
    
    handleWicket(data) {
        // Show wicket animation
        this.showWicketAnimation();
        
        // Update score
        this.updateScore(data);
        
        // Play sound (optional)
        // this.playSound('wicket');
    }
    
    showWicketAnimation() {
        const overlay = document.createElement('div');
        overlay.className = 'wicket-overlay';
        overlay.innerHTML = `
            <div class="wicket-animation">
                <h1 class="display-1">WICKET!</h1>
            </div>
        `;
        document.body.appendChild(overlay);
        
        setTimeout(() => {
            overlay.remove();
        }, 2000);
    }
    
    addCommentary(ball) {
        const commentary = document.getElementById('commentary');
        if (!commentary) return;
        
        const commentDiv = document.createElement('div');
        commentDiv.className = 'commentary-item mb-2 p-2 border-bottom';
        
        let text = '';
        if (ball.is_wicket) {
            text = `<strong class="text-danger">WICKET!</strong> ${ball.commentary || 'Batsman dismissed'}`;
        } else if (ball.runs === 6) {
            text = `<strong class="text-success">SIX!</strong> ${ball.commentary || 'Maximum!'}`;
        } else if (ball.runs === 4) {
            text = `<strong class="text-primary">FOUR!</strong> ${ball.commentary || 'Boundary!'}`;
        } else {
            text = ball.commentary || `${ball.runs} run(s)`;
        }
        
        commentDiv.innerHTML = `
            <p class="mb-0">${text}</p>
            <small class="text-muted">${new Date().toLocaleTimeString()}</small>
        `;
        
        commentary.insertBefore(commentDiv, commentary.firstChild);
        
        // Keep only last 20 items
        while (commentary.children.length > 20) {
            commentary.removeChild(commentary.lastChild);
        }
    }
    
    updateAnalytics(data) {
        // Update win probability
        if (data.win_probability) {
            const probBar = document.getElementById('win-prob-bar');
            if (probBar) {
                const prob = data.win_probability.batting_team;
                probBar.style.width = `${prob}%`;
                probBar.textContent = `${prob}%`;
                
                // Change color based on probability
                probBar.className = 'progress-bar';
                if (prob > 70) {
                    probBar.classList.add('bg-success');
                } else if (prob > 40) {
                    probBar.classList.add('bg-warning');
                } else {
                    probBar.classList.add('bg-danger');
                }
            }
        }
    }
    
    disconnect() {
        if (this.socket) {
            this.socket.emit('unsubscribe_match', {
                match_id: this.matchId
            });
            this.socket.disconnect();
        }
    }
}

// Initialize when page loads
document.addEventListener('DOMContentLoaded', () => {
    const matchId = document.getElementById('match-id')?.value;
    if (matchId) {
        window.liveLineClient = new LiveLineClient(matchId);
    }
});

// Cleanup on page unload
window.addEventListener('beforeunload', () => {
    if (window.liveLineClient) {
        window.liveLineClient.disconnect();
    }
});