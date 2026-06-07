import React, { useState } from 'react';
import axios from 'axios';

const SearchSection = ({ isSearching, setIsSearching, setSearchResults, showError }) => {
  const [searchQuery, setSearchQuery] = useState('');

  const handleSearch = async () => {
    if (isSearching) return;

    const query = searchQuery.trim();
    if (!query) {
      showError('Please enter a channel name to search');
      return;
    }

    setIsSearching(true);

    try {
      const response = await axios.post('http://localhost:5002/api/search-channels', {
        query: query
      });

      if (response.data.channels && response.data.channels.length > 0) {
        setSearchResults(response.data.channels);
      } else {
        setSearchResults([]);
        showError('No channels found. Try a different search term.');
      }
    } catch (error) {
      console.error('Search error:', error);
      showError(error.response?.data?.error || 'Search failed. Please try again.');
    } finally {
      setIsSearching(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      handleSearch();
    }
  };

  return (
    <div className="search-section">
      <div className="search-form">
        <input
          type="text"
          placeholder="Enter YouTube channel name to search..."
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          onKeyPress={handleKeyPress}
        />
        <button onClick={handleSearch} disabled={isSearching}>
          <i className={`fas ${isSearching ? 'fa-spinner fa-spin' : 'fa-search'}`}></i>
          {isSearching ? ' Searching...' : ' Search Channels'}
        </button>
      </div>
      {isSearching && (
        <div className="loading-spinner">
          <i className="fas fa-spinner fa-spin"></i> Searching channels...
        </div>
      )}
    </div>
  );
};

export default SearchSection;
