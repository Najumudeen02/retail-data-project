from unittest.mock import Mock, patch

from extraction import extract_posts

def test_extract_posts_success():

    #Arrange
    sample_posts = [
        {
            "user_id": 10,
            "post_id": 101,
            "title": "Retail order",
            "updated_at": "2026-09-15T10:00:00"
        }
    ]

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = sample_posts

     # Act
    with patch("extraction.requests.get",
               return_value=mock_response):
        result = extract_posts()

    # Assert
    assert result == sample_posts