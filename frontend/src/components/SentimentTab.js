import React, { useEffect, useRef } from 'react';
import { Chart as ChartJS, ArcElement, Tooltip, Legend } from 'chart.js';
import { Doughnut } from 'react-chartjs-2';

ChartJS.register(ArcElement, Tooltip, Legend);

const SentimentTab = ({ data }) => {
  const { sentiment_analysis } = data;

  const formatDate = (dateString) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    });
  };

  const createChartData = (sentimentBreakdown) => {
    return {
      labels: ['Positive', 'Neutral', 'Negative'],
      datasets: [
        {
          data: [
            sentimentBreakdown.positive,
            sentimentBreakdown.neutral,
            sentimentBreakdown.negative
          ],
          backgroundColor: ['#4CAF50', '#FF9800', '#F44336'],
          borderWidth: 2,
          borderColor: '#fff'
        }
      ]
    };
  };

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        position: 'bottom'
      }
    }
  };

  if (!sentiment_analysis || sentiment_analysis.length === 0) {
    return (
      <div className="section">
        <h2>
          <i className="fas fa-heart"></i> Sentiment Analysis
        </h2>
        <p className="no-data">No sentiment analysis data available.</p>
      </div>
    );
  }

  return (
    <div className="section">
      <h2>
        <i className="fas fa-heart"></i> Sentiment Analysis
      </h2>
      <div className="sentiment-container">
        {sentiment_analysis.map((videoData, index) => (
          <div key={index} className="sentiment-card">
            <div className="video-info">
              <img src={videoData.video.thumbnail} alt={videoData.video.title} />
              <div className="video-details">
                <h4>{videoData.video.title}</h4>
                <p className="video-date">
                  Published: {formatDate(videoData.video.published_at)}
                </p>
                <p className="comment-count">
                  Total Comments Analyzed: {videoData.total_comments}
                </p>
              </div>
            </div>
            <div className="sentiment-analysis">
              <div className="chart-container">
                <Doughnut 
                  data={createChartData(videoData.sentiment_breakdown)} 
                  options={chartOptions}
                />
              </div>
              <div className="sentiment-breakdown">
                <div className="sentiment-stat positive">
                  <span className="percentage">{videoData.sentiment_breakdown.positive}%</span>
                  <span className="label">Positive</span>
                </div>
                <div className="sentiment-stat neutral">
                  <span className="percentage">{videoData.sentiment_breakdown.neutral}%</span>
                  <span className="label">Neutral</span>
                </div>
                <div className="sentiment-stat negative">
                  <span className="percentage">{videoData.sentiment_breakdown.negative}%</span>
                  <span className="label">Negative</span>
                </div>
              </div>
            </div>
            <div className="sample-comments">
              <h5>Sample Comments:</h5>
              
              {/* Language breakdown section */}
              {videoData.language_breakdown && Object.keys(videoData.language_breakdown).length > 0 && (
                <div className="language-breakdown">
                  <h6>🌍 Languages Detected:</h6>
                  <div className="language-stats">
                    {Object.entries(videoData.language_breakdown).map(([lang, percentage]) => (
                      <span key={lang} className="language-tag">
                        {lang}: {percentage}%
                      </span>
                    ))}
                  </div>
                </div>
              )}
              
              {/* Translation statistics */}
              {videoData.translation_stats && (
                <div className="translation-stats">
                  <h6>🔄 Translation Stats:</h6>
                  <span className="stat-item">
                    Translated: {videoData.translation_stats.translated}
                  </span>
                  <span className="stat-item">
                    Original: {videoData.translation_stats.original}
                  </span>
                </div>
              )}
              
              <div className="comments-grid">
                {['positive', 'neutral', 'negative'].map((sentiment) => (
                  <div key={sentiment} className={`comment-category ${sentiment}`}>
                    <h6>{sentiment.charAt(0).toUpperCase() + sentiment.slice(1)}</h6>
                    {videoData.sample_comments[sentiment].length > 0 ? (
                      videoData.sample_comments[sentiment].map((comment, idx) => (
                        <div key={idx} className="sample-comment">
                          <p>"{comment.text}"</p>
                          {comment.processed_text && comment.processed_text !== comment.text && (
                            <p className="processed-text">Processed: "{comment.processed_text}"</p>
                          )}
                          <div className="comment-metadata">
                            <small>- {comment.author}</small>
                            {comment.sentiment_score && (
                              <span className="sentiment-score">
                                Score: {comment.sentiment_score}
                              </span>
                            )}
                            {comment.detected_language && comment.detected_language !== 'en' && (
                              <span className="language-indicator">
                                🌐 {comment.detected_language}
                                {comment.was_translated && " (translated)"}
                              </span>
                            )}
                          </div>
                          {comment.detailed_scores && (
                            <div className="detailed-scores">
                              <small>
                                Pos: {(comment.detailed_scores.positive * 100).toFixed(1)}% |
                                Neu: {(comment.detailed_scores.neutral * 100).toFixed(1)}% |
                                Neg: {(comment.detailed_scores.negative * 100).toFixed(1)}%
                              </small>
                            </div>
                          )}
                        </div>
                      ))
                    ) : (
                      <p className="no-comments">No comments available</p>
                    )}
                  </div>
                ))}
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default SentimentTab;
