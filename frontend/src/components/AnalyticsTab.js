import React from 'react';

const AnalyticsTab = ({ data }) => {
  const formatNumber = (num) => {
    if (num === 'Hidden' || num === 'Unknown') return num;
    return parseInt(num).toLocaleString();
  };

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    });
  };

  return (
    <div className="section">
      <h2>
        <i className="fas fa-chart-line"></i> Channel Analytics
      </h2>
      <div className="channel-details">
        <div className="channel-header">
          <img src={data.thumbnail} alt="Channel Thumbnail" />
          <div className="channel-info">
            <h3>{data.title}</h3>
            <p>
              {data.description.length > 300
                ? data.description.substring(0, 300) + '...'
                : data.description}
            </p>
            <p className="channel-date">Created: {formatDate(data.created_date)}</p>
          </div>
        </div>
        <div className="stats-grid">
          <div className="stat-card">
            <i className="fas fa-users"></i>
            <h4>Subscribers</h4>
            <p>{formatNumber(data.subscriber_count)}</p>
          </div>
          <div className="stat-card">
            <i className="fas fa-eye"></i>
            <h4>Total Views</h4>
            <p>{formatNumber(data.view_count)}</p>
          </div>
          <div className="stat-card">
            <i className="fas fa-video"></i>
            <h4>Total Videos</h4>
            <p>{formatNumber(data.video_count)}</p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default AnalyticsTab;
