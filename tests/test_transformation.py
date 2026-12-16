from transformation import transform_posts

def test_trasnformation_single_post():
    #Arrange : prepare the input
    posts =[
        {
            "user_id":10,
            "post_id":101,
            "title": "First retail post",
            "updated_at": "2026-09-15T10:00:00"
        }
    ]
    # Act: execute the function
    result = transform_posts(posts)

    # Assert: verify the output
    assert len(result) == 1
    assert result[0]["post_id"] == 101
    assert result[0]["title"] == "First retail post"