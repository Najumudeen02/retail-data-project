import pytest

from transformation import filter_incremental_posts

@pytest.fixture
def sample_posts():
    return [
        {"post_id": 101, "updated_at": "2026-09-15T10:00:00"},
        {"post_id": 102, "updated_at": "2026-09-15T12:00:00"},
        {"post_id": 103, "updated_at": "2026-09-15T15:00:00"}
    ]

@pytest.mark.parametrize(
    "last_run, expected_ids",
    [
        (None, [101, 102, 103]),
        ("2026-09-15T12:00:00", [103]),
        ("2026-09-15T16:00:00", []),
        ("2026-09-15T10:00:00", [102, 103])
    ]
)



def test_filter_incremental_posts(last_run,expected_ids,sample_posts):

    #Arrange
    #last_run = "2026-09-15T12:00:00"

    #posts = [
     #   {"post_id": 101, "updated_at": "2026-09-15T10:00:00"},
      #  {"post_id": 102, "updated_at": "2026-09-15T12:00:00"},
       # {"post_id": 103, "updated_at": "2026-09-15T15:00:00"}
    #]

    # Act
    result = filter_incremental_posts(sample_posts, last_run)
    actual_ids = [post["post_id"] for post in result]
   
   # for post in result:
    #actual_ids.append(post["post_id"])
    
    # Assert
    assert actual_ids == expected_ids
    
    
    