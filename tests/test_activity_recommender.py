from src.activity_recommender import (
    recommend_activity,
    get_available_categories,
    get_all_recommendations,
)


def test_get_available_categories():
    categories = get_available_categories()

    assert isinstance(categories, list)
    assert len(categories) > 0


def test_get_all_recommendations():
    recommendations = get_all_recommendations()

    assert isinstance(recommendations, dict)
    assert len(recommendations) > 0


def test_get_all_recommendations_returns_copy():
    recommendations = get_all_recommendations()
    original = get_all_recommendations()

    assert recommendations == original
    assert recommendations is not original


def test_recommend_activity_valid_category():
    category = get_available_categories()[0]

    result = recommend_activity(category)

    assert result.startswith("Recommended activity:")


def test_recommend_activity_normalizes_category():
    category = get_available_categories()[0]

    result = recommend_activity(f"  {category.upper()}  ")

    assert result.startswith("Recommended activity:")


def test_recommend_activity_invalid_category():
    result = recommend_activity("invalid_category")

    assert result == (
        "Sorry, I don't have recommendations for that category yet."
    )


def test_recommend_activity_without_category():
    result = recommend_activity()

    assert result.startswith("Recommended activity:")