import React, { useState, useEffect } from 'react';
import axios from 'axios';

const SelectedChannel = ({ channelId, onChangeChannel, activeTab, setActiveTab }) => {
  const [channelSummary, setChannelSummary] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadChannelSummary = async () => {
      try {
        setLoading(true);
        const response = await axios.post('http://localhost:5002/api/channel-summary', {
          channel_id: channelId
        });
        setChannelSummary(response.data);
      } catch (error) {
        console.error('Error loading channel summary:', error);
      } finally {
        setLoading(false);
      }
    };

    if (channelId) {
      loadChannelSummary();
    }
  }, [channelId]);

  if (loading) {
    return (
      <div className="selected-channel">
        <div className="loading-message">
          <i className="fas fa-spinner fa-spin"></i> Loading channel info...
        </div>
      </div>
    );
  }

  if (!channelSummary) {
    return null;
  }

  return (
    <div className="selected-channel">
      <div className="channel-summary">
        <img src={channelSummary.thumbnail} alt="Channel Thumbnail" />
        <div className="channel-basic-info">
          <h3>{channelSummary.title}</h3>
          <p>
            {channelSummary.description.length > 100
              ? channelSummary.description.substring(0, 100) + '...'
              : channelSummary.description}
          </p>
        </div>
        <button onClick={onChangeChannel}>
          <i className="fas fa-exchange-alt"></i> Change Channel
        </button>
      </div>

      <div className="analysis-tabs">
        <button
          className={`tab-button ${activeTab === 'analytics' ? 'active' : ''}`}
          onClick={() => setActiveTab('analytics')}
        >
          <i className="fas fa-chart-line"></i> Analytics
        </button>
        <button
          className={`tab-button ${activeTab === 'playlists' ? 'active' : ''}`}
          onClick={() => setActiveTab('playlists')}
        >
          <i className="fas fa-list"></i> Playlists
        </button>
        <button
          className={`tab-button ${activeTab === 'sentiment' ? 'active' : ''}`}
          onClick={() => setActiveTab('sentiment')}
        >
          <i className="fas fa-heart"></i> Analysis
        </button>
      </div>
    </div>
  );
};

export default SelectedChannel;
