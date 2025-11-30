from datetime import datetime
from typing import List


class CommunityAgent:

    def analyze_need(self, query: str):
        q = query.lower()

        if "food" in q or "ration" in q:
            return {
                "need_type": "Food Assistance",
                "recommended_action": "Connect to local food banks or NGOs.",
                "priority_score": 0.85
            }

        if "medical" in q or "doctor" in q or "hospital" in q:
            return {
                "need_type": "Medical Assistance",
                "recommended_action": "Direct to hospital or emergency services.",
                "priority_score": 0.92
            }

        if "education" in q or "school" in q or "study" in q:
            return {
                "need_type": "Educational Support",
                "recommended_action": "Share scholarship or study-help centers.",
                "priority_score": 0.70
            }

        return {
            "need_type": "General Help",
            "recommended_action": "Forward request to volunteers.",
            "priority_score": 0.50
        }

    def skill_score(self, vol_skills: List[str], req_skills: List[str]) -> tuple[float, List[str]]:
        vol_set = set(map(str.lower, vol_skills))
        req_set = set(map(str.lower, req_skills))

        matched = list(vol_set.intersection(req_set))
        score = len(matched) / max(len(req_set), 1)

        return score, matched

    def availability_ok(self, vol_from, vol_until, needed_by) -> tuple[bool, str]:
        f = datetime.strptime(vol_from, "%H:%M")
        u = datetime.strptime(vol_until, "%H:%M")
        n = datetime.strptime(needed_by, "%H:%M")

        if f <= n <= u:
            return True, "Volunteer available."
        return False, "Volunteer unavailable."

    def proximity_score(self, km: float) -> tuple[float, str]:
        if km < 2:
            return 1.0, "Very close."
        if km < 5:
            return 0.7, "Nearby."
        if km < 10:
            return 0.4, "Medium distance."
        return 0.1, "Far away."
