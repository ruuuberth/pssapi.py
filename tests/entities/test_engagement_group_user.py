import pssapi


def test_engagement_group_user_attacked_engagement_group_user_ids_list():
    engagement_group_user = pssapi.entities.EngagementGroupUser({"EngagementGroupUserId": 1122, "AttackedEngagementGroupUserIds": "1109,1080,1080,1101"})
    assert engagement_group_user.attacked_engagement_group_user_ids_list == [1109, 1080, 1080, 1101]


def test_engagement_group_user_attacked_engagement_group_user_ids_list_empty():
    engagement_group_user = pssapi.entities.EngagementGroupUser({"EngagementGroupUserId": 1123, "AttackedEngagementGroupUserIds": None})
    assert engagement_group_user.attacked_engagement_group_user_ids_list == []
