
import React, { useState, useEffect, useRef } from 'react';
import axios from 'axios';

function App() {
  const [searchQuery, setSearchQuery] = useState('');
  const [error, setError] = useState('');
  const [searchResults, setSearchResults] = useState([]);
  const [isSearching, setIsSearching] = useState(false);
  const [selectedChannel, setSelectedChannel] = useState(null);
  const [analytics, setAnalytics] = useState(null);
  const [playlists, setPlaylists] = useState([]);
  const [sentiment, setSentiment] = useState([]);
  const [activeTab, setActiveTab] = useState('analytics');
  const [loadingTab, setLoadingTab] = useState(false);

  const showError = (message) => {
    setError(message);
    setTimeout(() => setError(''), 5000);
  };

  const handleSearch = async () => {
    if (isSearching) return;
    const query = searchQuery.trim();
    if (!query) {
      showError('Please enter a channel name to search');
      return;
    }
    setIsSearching(true);
    setError('');
    setSelectedChannel(null);
    setAnalytics(null);
    setPlaylists([]);
    setSentiment([]);
    try {
      const response = await axios.post('http://localhost:5002/api/search-channels', { query });
      if (response.data.channels && response.data.channels.length > 0) {
        setSearchResults(response.data.channels);
      } else {
        setSearchResults([]);
        showError('No channels found. Try a different search term.');
      }
    } catch (error) {
      showError('Failed to search channels. Please try again.');
    } finally {
      setIsSearching(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      handleSearch();
    }
  };


  const formatNumber = (num) => {
    if (num === 'Hidden' || num === 'Unknown') return num;
    if (isNaN(num)) return num;
    return parseInt(num).toLocaleString();
  };

  const handleSelectChannel = async (channel) => {
    setSelectedChannel(channel);
    setActiveTab('analytics');
    setAnalytics(null);
    setPlaylists([]);
    setSentiment([]);
    await fetchTabData('analytics', channel.id);
  };

  const fetchTabData = async (tab, channelId = null) => {
    setLoadingTab(true);
    const id = channelId || (selectedChannel && selectedChannel.id);
    if (!id) return;
    try {
      if (tab === 'analytics') {
        const res = await axios.post('http://localhost:5002/api/channel-analytics', { channel_id: id });
        setAnalytics(res.data);
      } else if (tab === 'playlists') {
        const res = await axios.post('http://localhost:5002/api/channel-playlists', { channel_id: id });
        setPlaylists(res.data.playlists || []);
      } else if (tab === 'sentiment') {
        const res = await axios.post('http://localhost:5002/api/sentiment-analysis', { channel_id: id });
        setSentiment(res.data.sentiment_analysis || []);
      }
    } catch (err) {
      showError('Failed to load data.');
    } finally {
      setLoadingTab(false);
    }
  };

  const handleTabChange = (tab) => {
    setActiveTab(tab);
    fetchTabData(tab);
  };

  const handleBackToSearch = () => {
    setSelectedChannel(null);
    setAnalytics(null);
    setPlaylists([]);
    setSentiment([]);
    setActiveTab('analytics');
  };

  // Dynamically load Chart.js from CDN if not already loaded
  useEffect(() => {
    if (!window.Chart) {
      const script = document.createElement('script');
      script.src = 'https://cdn.jsdelivr.net/npm/chart.js';
      script.async = true;
      document.body.appendChild(script);
    }
  }, []);

  // Helper to render pie chart for a video's sentiment
  const SentimentPie = ({ breakdown, chartId }) => {
    const canvasRef = useRef(null);
    useEffect(() => {
      if (!window.Chart || !canvasRef.current) return;
      // Destroy previous chart instance if exists
      if (canvasRef.current._chartInstance) {
        canvasRef.current._chartInstance.destroy();
      }
      const data = {
        labels: ['Positive', 'Neutral', 'Negative'],
        datasets: [{
          data: [breakdown.positive, breakdown.neutral, breakdown.negative],
          backgroundColor: ['#4CAF50', '#FF9800', '#F44336'],
        }]
      };
      const chart = new window.Chart(canvasRef.current, {
        type: 'pie',
        data,
        options: {
          plugins: {
            legend: { display: true, position: 'bottom' }
          },
          responsive: true,
          maintainAspectRatio: false,
        }
      });
      canvasRef.current._chartInstance = chart;
      // Cleanup
      return () => { chart.destroy(); };
    }, [breakdown]);
    return (
      <div style={{ width: 120, height: 120, margin: '0 auto' }}>
        <canvas ref={canvasRef} id={chartId} width={120} height={120} />
      </div>
    );
  };

  return (
    <div style={{
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
      minHeight: '100vh',
      fontFamily: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
      color: '#333',
      margin: 0,
      padding: 0
    }}>
      <div style={{
        maxWidth: '1200px',
        margin: '0 auto',
        padding: '20px'
      }}>
        <header style={{
          textAlign: 'center',
          color: 'white',
          marginBottom: '40px',
          padding: '20px'
        }}>
          <h1 style={{
            fontSize: '2.5rem',
            marginBottom: '10px',
            fontWeight: 700
          }}>
            🎬 YouTube Channel Insights Dashboard
          </h1>
          <p style={{
            fontSize: '1.1rem',
            opacity: 0.9
          }}>
            Get comprehensive analytics, playlists, and sentiment analysis for any YouTube channel
          </p>
        </header>

        {!selectedChannel && (
          <>
            <div style={{
              background: 'white',
              padding: '30px',
              borderRadius: '15px',
              boxShadow: '0 10px 30px rgba(0, 0, 0, 0.1)',
              marginBottom: '30px'
            }}>
              <div style={{
                display: 'flex',
                gap: '10px',
                alignItems: 'center'
              }}>
                <input
                  type="text"
                  placeholder="Enter YouTube channel name to search..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  onKeyPress={handleKeyPress}
                  style={{
                    flex: 1,
                    padding: '12px 16px',
                    border: '2px solid #ddd',
                    borderRadius: '8px',
                    fontSize: '16px',
                    outline: 'none'
                  }}
                />
                <button
                  onClick={handleSearch}
                  disabled={isSearching}
                  style={{
                    padding: '12px 24px',
                    backgroundColor: isSearching ? '#ccc' : '#667eea',
                    color: 'white',
                    border: 'none',
                    borderRadius: '8px',
                    fontSize: '16px',
                    cursor: isSearching ? 'not-allowed' : 'pointer'
                  }}
                >
                  {isSearching ? 'Searching...' : '🔍 Search'}
                </button>
              </div>
            </div>

            {error && (
              <div style={{
                backgroundColor: '#f8d7da',
                color: '#721c24',
                padding: '12px',
                borderRadius: '8px',
                margin: '20px 0',
                border: '1px solid #f5c6cb'
              }}>
                {error}
              </div>
            )}

            {searchResults.length > 0 && (
              <div style={{
                background: 'white',
                padding: '30px',
                borderRadius: '15px',
                boxShadow: '0 10px 30px rgba(0, 0, 0, 0.1)',
                marginBottom: '30px'
              }}>
                <h2 style={{ marginBottom: '20px', color: '#333' }}>
                  📋 Search Results
                </h2>
                <div style={{
                  display: 'grid',
                  gap: '20px',
                  gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))'
                }}>
                  {searchResults.map((channel) => (
                    <div key={channel.id} style={{
                      border: '1px solid #ddd',
                      borderRadius: '12px',
                      padding: '20px',
                      backgroundColor: '#f9f9f9'
                    }}>
                      <div style={{ display: 'flex', alignItems: 'center', marginBottom: '15px' }}>
                        <img
                          src={channel.thumbnail}
                          alt={channel.title}
                          style={{
                            width: '60px',
                            height: '60px',
                            borderRadius: '50%',
                            marginRight: '15px'
                          }}
                        />
                        <div>
                          <h4 style={{ margin: 0, marginBottom: '5px' }}>{channel.title}</h4>
                          <p style={{
                            margin: 0,
                            color: '#666',
                            fontSize: '14px'
                          }}>
                            {channel.description.length > 100 ?
                              channel.description.substring(0, 100) + '...' :
                              channel.description}
                          </p>
                        </div>
                      </div>
                      <div style={{
                        display: 'flex',
                        justifyContent: 'space-between',
                        alignItems: 'center',
                        marginBottom: '15px',
                        fontSize: '14px',
                        color: '#666'
                      }}>
                        <span>
                          👥 {formatNumber(channel.subscriber_count)} subscribers
                        </span>
                        <span>
                          📹 {formatNumber(channel.video_count)} videos
                        </span>
                      </div>
                      <button
                        onClick={() => handleSelectChannel(channel)}
                        style={{
                          width: '100%',
                          padding: '10px',
                          backgroundColor: '#667eea',
                          color: 'white',
                          border: 'none',
                          borderRadius: '8px',
                          cursor: 'pointer',
                          fontSize: '14px'
                        }}
                      >
                        ✅ Select Channel
                      </button>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {searchResults.length === 0 && !isSearching && (
              <div style={{
                color: 'white',
                textAlign: 'center',
                marginTop: '40px',
                padding: '20px'
              }}>
                <h2 style={{ marginBottom: '20px' }}>🎉 React YouTube Dashboard</h2>
                <p style={{ marginBottom: '10px' }}>Search for any YouTube channel to get started!</p>
                <p>Try: "TED", "National Geographic", "MrBeast", "Veritasium"</p>
              </div>
            )}
          </>
        )}

        {selectedChannel && (
          <div style={{ background: 'white', borderRadius: '15px', boxShadow: '0 10px 30px rgba(0,0,0,0.1)', padding: 30 }}>
            <div style={{ display: 'flex', alignItems: 'center', marginBottom: 20 }}>
              <img src={selectedChannel.thumbnail} alt={selectedChannel.title} style={{ width: 80, height: 80, borderRadius: '50%', marginRight: 20 }} />
              <div>
                <h2 style={{ margin: 0 }}>{selectedChannel.title}</h2>
                <p style={{ margin: 0, color: '#666' }}>{selectedChannel.description}</p>
              </div>
              <button onClick={handleBackToSearch} style={{ marginLeft: 'auto', background: '#eee', border: 'none', borderRadius: 8, padding: '8px 16px', cursor: 'pointer' }}>🔄 Change Channel</button>
            </div>
            <div style={{ display: 'flex', gap: 10, marginBottom: 20 }}>
              <button onClick={() => handleTabChange('analytics')} style={{ background: activeTab === 'analytics' ? '#667eea' : '#eee', color: activeTab === 'analytics' ? 'white' : '#333', border: 'none', borderRadius: 8, padding: '10px 20px', cursor: 'pointer' }}>📊 Analytics</button>
              <button onClick={() => handleTabChange('playlists')} style={{ background: activeTab === 'playlists' ? '#667eea' : '#eee', color: activeTab === 'playlists' ? 'white' : '#333', border: 'none', borderRadius: 8, padding: '10px 20px', cursor: 'pointer' }}>📂 Playlists</button>
              <button onClick={() => handleTabChange('sentiment')} style={{ background: activeTab === 'sentiment' ? '#667eea' : '#eee', color: activeTab === 'sentiment' ? 'white' : '#333', border: 'none', borderRadius: 8, padding: '10px 20px', cursor: 'pointer' }}>💬 Sentiment</button>
            </div>
            {loadingTab && <div style={{ textAlign: 'center', color: '#667eea', margin: 20 }}>Loading...</div>}
            {!loadingTab && activeTab === 'analytics' && analytics && (
              <div style={{ marginTop: 20 }}>
                <h3>Channel Analytics</h3>
                <div style={{ display: 'flex', gap: 30, marginTop: 20 }}>
                  <div style={{ background: '#f5f5f5', borderRadius: 10, padding: 20, flex: 1, textAlign: 'center' }}>
                    <div style={{ fontSize: 32 }}>👥</div>
                    <div>Subscribers</div>
                    <div style={{ fontWeight: 700, fontSize: 20 }}>{formatNumber(analytics.subscriber_count)}</div>
                  </div>
                  <div style={{ background: '#f5f5f5', borderRadius: 10, padding: 20, flex: 1, textAlign: 'center' }}>
                    <div style={{ fontSize: 32 }}>📹</div>
                    <div>Total Videos</div>
                    <div style={{ fontWeight: 700, fontSize: 20 }}>{formatNumber(analytics.video_count)}</div>
                  </div>
                  <div style={{ background: '#f5f5f5', borderRadius: 10, padding: 20, flex: 1, textAlign: 'center' }}>
                    <div style={{ fontSize: 32 }}>👁️</div>
                    <div>Total Views</div>
                    <div style={{ fontWeight: 700, fontSize: 20 }}>{formatNumber(analytics.view_count)}</div>
                  </div>
                </div>
                <div style={{ marginTop: 20, color: '#666' }}>
                  <div>Created: {analytics.created_date}</div>
                </div>
              </div>
            )}
            {!loadingTab && activeTab === 'playlists' && (
              <div style={{ marginTop: 20 }}>
                <h3>Channel Playlists</h3>
                {playlists.length === 0 ? (
                  <div style={{ color: '#999', marginTop: 10 }}>No public playlists found.</div>
                ) : (
                  <div style={{ display: 'grid', gap: 20, gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', marginTop: 10 }}>
                    {playlists.map((pl) => (
                      <div key={pl.id} style={{ background: '#f5f5f5', borderRadius: 10, padding: 15 }}>
                        <img src={pl.thumbnail} alt={pl.title} style={{ width: '100%', borderRadius: 8, marginBottom: 10 }} />
                        <div style={{ fontWeight: 600 }}>{pl.title}</div>
                        <div style={{ color: '#666', fontSize: 13, margin: '8px 0' }}>{pl.description.length > 80 ? pl.description.substring(0, 80) + '...' : pl.description}</div>
                        <div style={{ fontSize: 13 }}>🎬 {pl.video_count} videos</div>
                        <a href={pl.youtube_url} target="_blank" rel="noopener noreferrer" style={{ color: '#667eea', fontSize: 13, textDecoration: 'none', marginTop: 8, display: 'inline-block' }}>View on YouTube</a>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}
            {!loadingTab && activeTab === 'sentiment' && (
              <div style={{ marginTop: 20 }}>
                <h3>Sentiment Analysis (Recent Videos)</h3>
                {sentiment.length === 0 ? (
                  <div style={{ color: '#999', marginTop: 10 }}>No sentiment analysis data available.</div>
                ) : (
                  <div style={{ display: 'flex', flexDirection: 'column', gap: 30 }}>
                    {sentiment.map((video, idx) => (
                      <div key={idx} style={{ background: '#f5f5f5', borderRadius: 10, padding: 20 }}>
                        <div style={{ display: 'flex', alignItems: 'center', marginBottom: 10 }}>
                          <img src={video.video.thumbnail} alt={video.video.title} style={{ width: 80, height: 45, borderRadius: 6, marginRight: 15 }} />
                          <div>
                            <div style={{ fontWeight: 600 }}>{video.video.title}</div>
                            <div style={{ color: '#666', fontSize: 13 }}>Published: {video.video.published_at}</div>
                            <div style={{ color: '#666', fontSize: 13 }}>Total Comments Analyzed: {video.total_comments}</div>
                          </div>
                        </div>
                        <div style={{ display: 'flex', gap: 20, marginBottom: 10, alignItems: 'center' }}>
                          <SentimentPie breakdown={video.sentiment_breakdown} chartId={`sentiment-pie-${idx}`} />
                          <div style={{ display: 'flex', flex: 1, gap: 20 }}>
                            <div style={{ flex: 1, textAlign: 'center' }}>
                              <div style={{ fontWeight: 600, color: '#4CAF50' }}>{video.sentiment_breakdown.positive}%</div>
                              <div style={{ color: '#4CAF50' }}>Positive</div>
                            </div>
                            <div style={{ flex: 1, textAlign: 'center' }}>
                              <div style={{ fontWeight: 600, color: '#FF9800' }}>{video.sentiment_breakdown.neutral}%</div>
                              <div style={{ color: '#FF9800' }}>Neutral</div>
                            </div>
                            <div style={{ flex: 1, textAlign: 'center' }}>
                              <div style={{ fontWeight: 600, color: '#F44336' }}>{video.sentiment_breakdown.negative}%</div>
                              <div style={{ color: '#F44336' }}>Negative</div>
                            </div>
                          </div>
                        </div>
                        <div style={{ marginTop: 10 }}>
                          <div style={{ fontWeight: 600, marginBottom: 5 }}>Sample Comments:</div>
                          <div style={{ display: 'flex', gap: 20 }}>
                            {['positive', 'neutral', 'negative'].map((sent, i) => (
                              <div key={i} style={{ flex: 1 }}>
                                <div style={{ fontWeight: 500, marginBottom: 5, color: sent === 'positive' ? '#4CAF50' : sent === 'neutral' ? '#FF9800' : '#F44336' }}>{sent.charAt(0).toUpperCase() + sent.slice(1)}</div>
                                {video.sample_comments[sent] && video.sample_comments[sent].length > 0 ? (
                                  video.sample_comments[sent].map((comment, j) => (
                                    <div key={j} style={{ background: '#fff', borderRadius: 6, padding: 8, marginBottom: 6, fontSize: 13 }}>
                                      <div>"{comment.text}"</div>
                                      <div style={{ color: '#888', fontSize: 11 }}>- {comment.author}</div>
                                      {comment.sentiment_score !== undefined && (
                                        <div style={{ color: '#aaa', fontSize: 11 }}>Score: {comment.sentiment_score}</div>
                                      )}
                                    </div>
                                  ))
                                ) : (
                                  <div style={{ color: '#bbb', fontSize: 12 }}>No comments available</div>
                                )}
                              </div>
                            ))}
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
