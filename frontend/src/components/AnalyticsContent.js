import React, { useState, useEffect } from 'react';
import axios from 'axios';
import AnalyticsTab from './AnalyticsTab';
import PlaylistsTab from './PlaylistsTab';
import SentimentTab from './SentimentTab';

const AnalyticsContent = ({ channelId, activeTab, showError }) => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    const loadTabData = async () => {
      if (!channelId) return;

      const endpoints = {
        analytics: '/api/channel-analytics',
        playlists: '/api/channel-playlists',
        sentiment: '/api/sentiment-analysis'
      };

      try {
        setLoading(true);
        const response = await axios.post(`http://localhost:5002${endpoints[activeTab]}`, {
          channel_id: channelId
        });
        setData(response.data);
      } catch (error) {
        console.error(`Error loading ${activeTab} data:`, error);
        showError(error.response?.data?.error || `Failed to load ${activeTab} data`);
      } finally {
        setLoading(false);
      }
    };

    loadTabData();
  }, [channelId, activeTab, showError]);

  if (loading) {
    return (
      <div className="results">
        <div className="section">
          <div className="loading-message">
            <i className="fas fa-spinner fa-spin"></i> Loading {activeTab}...
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="results">
      <div className={`tab-content ${activeTab === 'analytics' ? 'active' : ''}`}>
        {activeTab === 'analytics' && data && <AnalyticsTab data={data} />}
      </div>
      <div className={`tab-content ${activeTab === 'playlists' ? 'active' : ''}`}>
        {activeTab === 'playlists' && data && <PlaylistsTab data={data} />}
      </div>
      <div className={`tab-content ${activeTab === 'sentiment' ? 'active' : ''}`}>
        {activeTab === 'sentiment' && data && <SentimentTab data={data} />}
      </div>
    </div>
  );
};

export default AnalyticsContent;
