// ============================================================================
// FILE: static/js/analytics.js
// ============================================================================

/**
 * Analytics Visualization
 * =======================
 * Charts for cricket analytics
 */

class CricketAnalytics {
    constructor(matchId) {
        this.matchId = matchId;
        this.charts = {};
    }
    
    async loadWagonWheel(playerId) {
        const response = await fetch(`/api/analytics/matches/${this.matchId}/wagon-wheel/${playerId}`);
        const data = await response.json();
        
        this.renderWagonWheel(data);
    }
    
    renderWagonWheel(data) {
        const canvas = document.getElementById('wagonWheelCanvas');
        if (!canvas) return;
        
        const ctx = canvas.getContext('2d');
        const centerX = canvas.width / 2;
        const centerY = canvas.height / 2;
        const radius = Math.min(centerX, centerY) - 50;
        
        // Clear canvas
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        
        // Draw pitch circle
        ctx.beginPath();
        ctx.arc(centerX, centerY, 30, 0, 2 * Math.PI);
        ctx.fillStyle = '#90EE90';
        ctx.fill();
        ctx.strokeStyle = '#000';
        ctx.stroke();
        
        // Draw field boundary
        ctx.beginPath();
        ctx.arc(centerX, centerY, radius, 0, 2 * Math.PI);
        ctx.strokeStyle = '#333';
        ctx.stroke();
        
        // Draw shots
        data.shots.forEach(shot => {
            const angle = (shot.angle - 90) * Math.PI / 180;
            const distance = shot.distance * radius;
            
            const x = centerX + distance * Math.cos(angle);
            const y = centerY + distance * Math.sin(angle);
            
            // Draw line from center
            ctx.beginPath();
            ctx.moveTo(centerX, centerY);
            ctx.lineTo(x, y);
            ctx.strokeStyle = shot.is_boundary ? '#ff0000' : '#0000ff';
            ctx.lineWidth = 2;
            ctx.stroke();
            
            // Draw dot
            ctx.beginPath();
            ctx.arc(x, y, 5, 0, 2 * Math.PI);
            ctx.fillStyle = shot.runs === 6 ? '#ff0000' : 
                           shot.runs === 4 ? '#ffa500' : '#0000ff';
            ctx.fill();
        });
        
        // Add legend
        ctx.font = '14px Arial';
        ctx.fillStyle = '#000';
        ctx.fillText(`Total Runs: ${data.total_runs}`, 10, 20);
        ctx.fillText(`Boundaries: ${data.boundaries}`, 10, 40);
        ctx.fillText(`Sixes: ${data.sixes}`, 10, 60);
    }
    
    async loadManhattan(innings = 1) {
        const response = await fetch(`/api/analytics/matches/${this.matchId}/manhattan?innings=${innings}`);
        const data = await response.json();
        
        this.renderManhattan(data);
    }
    
    renderManhattan(data) {
        const ctx = document.getElementById('manhattanChart');
        if (!ctx) return;
        
        if (this.charts.manhattan) {
            this.charts.manhattan.destroy();
        }
        
        this.charts.manhattan = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: data.overs.map(o => `Over ${o.over}`),
                datasets: [{
                    label: 'Runs',
                    data: data.overs.map(o => o.runs),
                    backgroundColor: data.overs.map(o => 
                        o.wickets > 0 ? '#dc3545' : '#0d6efd'
                    )
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        display: false
                    },
                    title: {
                        display: true,
                        text: `Innings ${data.innings} - Runs per Over`
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        title: {
                            display: true,
                            text: 'Runs'
                        }
                    }
                }
            }
        });
    }
    
    async loadWorm() {
        const response = await fetch(`/api/analytics/matches/${this.matchId}/worm`);
        const data = await response.json();
        
        this.renderWorm(data);
    }
    
    renderWorm(data) {
        const ctx = document.getElementById('wormChart');
        if (!ctx) return;
        
        if (this.charts.worm) {
            this.charts.worm.destroy();
        }
        
        this.charts.worm = new Chart(ctx, {
            type: 'line',
            data: {
                datasets: [
                    {
                        label: 'Innings 1',
                        data: data.innings_1.map(d => ({
                            x: d.ball,
                            y: d.cumulative_runs
                        })),
                        borderColor: '#0d6efd',
                        fill: false
                    },
                    {
                        label: 'Innings 2',
                        data: data.innings_2.map(d => ({
                            x: d.ball,
                            y: d.cumulative_runs
                        })),
                        borderColor: '#dc3545',
                        fill: false
                    }
                ]
            },
            options: {
                responsive: true,
                plugins: {
                    title: {
                        display: true,
                        text: 'Run Progression'
                    }
                },
                scales: {
                    x: {
                        type: 'linear',
                        title: {
                            display: true,
                            text: 'Balls'
                        }
                    },
                    y: {
                        beginAtZero: true,
                        title: {
                            display: true,
                            text: 'Runs'
                        }
                    }
                }
            }
        });
    }
}

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    const matchId = document.getElementById('match-id')?.value;
    if (matchId) {
        const analytics = new CricketAnalytics(matchId);
        analytics.loadManhattan();
        analytics.loadWorm();
    }
});