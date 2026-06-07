import React from 'react';

const ChannelResults = ({ channels, onChannelSelect }) => {
  const formatNumber = (num) => {
    if (num === 'Hidden' || num === 'Unknown') return num;
    return parseInt(num).toLocaleString();
  };

  return (
    <div className="channel-results">
      <h2>
        <i className="fas fa-list"></i> Search Results
      </h2>
      <div className="channel-list">
        {channels.map((channel) => (
          <div key={channel.id} className="channel-result-card">
            <img src={channel.thumbnail} alt={channel.title} />
            <div className="channel-result-info">
              <h4>{channel.title}</h4>
              <p>
                {channel.description.length > 150
                  ? channel.description.substring(0, 150) + '...'
                  : channel.description}
              </p>
              <div className="channel-stats">
                <span>
                  <i className="fas fa-users"></i> {formatNumber(channel.subscriber_count)} subscribers
                </span>
                <span>
                  <i className="fas fa-video"></i> {formatNumber(channel.video_count)} videos
                </span>
              </div>
              <button
                className="select-channel-btn"
                onClick={() => onChannelSelect(channel.id)}
              >
                <i className="fas fa-check"></i> Select Channel
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default ChannelResults;
