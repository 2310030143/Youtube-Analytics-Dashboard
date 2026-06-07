import React from 'react';

const PlaylistsTab = ({ data }) => {
  const { playlists } = data;

  if (!playlists || playlists.length === 0) {
    return (
      <div className="section">
        <h2>
          <i className="fas fa-list"></i> Channel Playlists
        </h2>
        <p className="no-data">No public playlists found for this channel.</p>
      </div>
    );
  }

  return (
    <div className="section">
      <h2>
        <i className="fas fa-list"></i> Channel Playlists
      </h2>
      <div className="playlists-grid">
        {playlists.map((playlist) => (
          <div key={playlist.id} className="playlist-card">
            <img src={playlist.thumbnail} alt={playlist.title} />
            <div className="playlist-info">
              <h4>{playlist.title}</h4>
              <p>
                {playlist.description.length > 100
                  ? playlist.description.substring(0, 100) + '...'
                  : playlist.description}
              </p>
              <div className="playlist-meta">
                <span>
                  <i className="fas fa-video"></i> {playlist.video_count} videos
                </span>
                <a href={playlist.youtube_url} target="_blank" rel="noopener noreferrer">
                  <i className="fas fa-external-link-alt"></i> View on YouTube
                </a>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default PlaylistsTab;
