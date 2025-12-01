import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import random

class GoodAgent:
    """
    A personalized academic and wellness companion for students.
    Supports intellectual growth and emotional resilience.
    """
    
    def __init__(self, student_name: str, field_of_study: str):
        self.student_name = student_name
        self.field_of_study = field_of_study
        self.study_sessions = []
        self.wellness_checkins = []
        self.reading_list = []
        self.goals = []
        
    # ==================== ACADEMIC FEATURES ====================
    
    def recommend_papers(self, topic: str, count: int = 5) -> List[Dict]:
        """Recommend research papers based on topic and field."""
        print(f"\n📚 Recommended Papers on '{topic}' in {self.field_of_study}:\n")
        
        recommendations = [
            {
                "title": f"Recent Advances in {topic}",
                "authors": "Smith et al.",
                "year": 2024,
                "venue": "Journal of Advanced Research",
                "relevance": "High - Covers foundational concepts",
                "link": f"https://doi.org/example/{topic.lower().replace(' ', '-')}"
            },
            {
                "title": f"A Comprehensive Survey of {topic}",
                "authors": "Johnson & Lee",
                "year": 2023,
                "venue": "ACM Computing Surveys",
                "relevance": "High - Excellent overview paper",
                "link": f"https://doi.org/example/survey-{topic.lower()}"
            },
            {
                "title": f"Novel Approaches to {topic}",
                "authors": "Chen et al.",
                "year": 2024,
                "venue": "Nature",
                "relevance": "Medium - Cutting-edge research",
                "link": f"https://doi.org/example/novel-{topic.lower()}"
            }
        ]
        
        for i, paper in enumerate(recommendations[:count], 1):
            print(f"{i}. {paper['title']}")
            print(f"   Authors: {paper['authors']} ({paper['year']})")
            print(f"   Venue: {paper['venue']}")
            print(f"   Relevance: {paper['relevance']}")
            print(f"   Link: {paper['link']}\n")
        
        self.reading_list.extend(recommendations[:count])
        return recommendations[:count]
    
    def suggest_journals(self) -> List[str]:
        """Suggest essential journals based on field of study."""
        journal_db = {
            "computer science": [
                "ACM Transactions on Computer Systems",
                "IEEE Transactions on Pattern Analysis",
                "Journal of Machine Learning Research",
                "Communications of the ACM"
            ],
            "biology": [
                "Nature",
                "Science",
                "Cell",
                "PLOS Biology"
            ],
            "psychology": [
                "Psychological Science",
                "Journal of Personality and Social Psychology",
                "Cognitive Psychology",
                "Annual Review of Psychology"
            ],
            "default": [
                "Nature",
                "Science",
                "PNAS",
                "Journal of Advanced Research"
            ]
        }
        
        field_lower = self.field_of_study.lower()
        journals = journal_db.get(field_lower, journal_db["default"])
        
        print(f"\n📖 Essential Journals for {self.field_of_study}:\n")
        for i, journal in enumerate(journals, 1):
            print(f"{i}. {journal}")
        
        return journals
    
    def create_study_schedule(self, topics: List[str], days: int = 7) -> Dict:
        """Create a structured study schedule."""
        schedule = {}
        topics_per_day = max(1, len(topics) // days)
        
        print(f"\n📅 {days}-Day Study Schedule:\n")
        
        for day in range(days):
            date = datetime.now() + timedelta(days=day)
            day_topics = topics[day * topics_per_day:(day + 1) * topics_per_day]
            
            if not day_topics and topics:
                day_topics = [topics[-1]]
            
            schedule[date.strftime("%Y-%m-%d")] = {
                "topics": day_topics,
                "duration": "2-3 hours",
                "break_reminder": "Take 10-min breaks every hour"
            }
            
            print(f"Day {day + 1} ({date.strftime('%A, %B %d')})")
            print(f"  Topics: {', '.join(day_topics)}")
            print(f"  Duration: 2-3 hours")
            print(f"  💡 Tip: Take 10-minute breaks every hour\n")
        
        return schedule
    
    def break_down_topic(self, topic: str) -> List[str]:
        """Break down complex topic into manageable subtopics."""
        print(f"\n🔍 Breaking Down: '{topic}'\n")
        
        subtopics = [
            f"Introduction and Fundamentals of {topic}",
            f"Key Concepts and Terminology",
            f"Historical Development and Context",
            f"Current State of Research",
            f"Practical Applications",
            f"Critical Analysis and Debates",
            f"Future Directions"
        ]
        
        for i, subtopic in enumerate(subtopics, 1):
            print(f"{i}. {subtopic}")
        
        print("\n💡 Suggestion: Tackle one subtopic per study session")
        return subtopics
    
    # ==================== WELLNESS FEATURES ====================
    
    def wellness_checkin(self) -> Dict:
        """Perform a wellness check-in."""
        print(f"\n🌱 Hello {self.student_name}! Let's check in on how you're doing.\n")
        
        prompts = [
            "How are you feeling today? (1-10 scale)",
            "How's your stress level? (low/medium/high)",
            "Have you taken breaks today? (yes/no)",
            "How's your sleep been? (good/okay/poor)"
        ]
        
        print("I'd like to ask you a few questions:")
        for prompt in prompts:
            print(f"  • {prompt}")
        
        checkin_data = {
            "timestamp": datetime.now().isoformat(),
            "prompts": prompts
        }
        
        self.wellness_checkins.append(checkin_data)
        
        print("\n💚 Remember: Your wellbeing is just as important as your studies!")
        return checkin_data
    
    def suggest_coping_strategies(self, stress_level: str = "medium") -> List[str]:
        """Suggest healthy coping strategies based on stress level."""
        strategies = {
            "low": [
                "🧘 Practice gratitude - write 3 things you're thankful for",
                "🚶 Take a mindful walk outside",
                "📖 Read something for pleasure",
                "🎨 Engage in a creative hobby"
            ],
            "medium": [
                "🫁 Try box breathing: 4 counts in, hold 4, out 4, hold 4",
                "💪 Do 10 minutes of light exercise or stretching",
                "📝 Journal about what's on your mind",
                "☎️ Connect with a friend or family member",
                "🎵 Listen to calming music"
            ],
            "high": [
                "🆘 Consider reaching out to a counselor or therapist",
                "🧘 Practice progressive muscle relaxation",
                "🛑 Take a complete break from academic work for 30+ minutes",
                "💭 Use the 5-4-3-2-1 grounding technique",
                "🤝 Talk to someone you trust about how you're feeling",
                "📞 Contact your institution's student support services"
            ]
        }
        
        selected = strategies.get(stress_level.lower(), strategies["medium"])
        
        print(f"\n🌟 Coping Strategies for {stress_level.title()} Stress:\n")
        for strategy in selected:
            print(f"  {strategy}")
        
        print("\n💙 You're doing your best, and that's enough.")
        return selected
    
    def motivational_reminder(self) -> str:
        """Provide a motivational reminder."""
        reminders = [
            "🌟 Progress, not perfection. Every small step counts!",
            "💪 You've overcome challenges before. You can do this too.",
            "🎯 Remember why you started. Your goals are worth pursuing.",
            "🌱 Growth happens outside your comfort zone. Be patient with yourself.",
            "✨ Your effort matters more than immediate results.",
            "🧠 Rest is productive too. Your brain needs recovery time.",
            "🌈 Difficult doesn't mean impossible. You're more capable than you know.",
            "💚 Taking care of yourself isn't selfish - it's necessary.",
            "🎓 Learning is a journey. Enjoy the process, not just the destination.",
            "🌟 You're not behind. Everyone's timeline is different."
        ]
        
        reminder = random.choice(reminders)
        print(f"\n{reminder}\n")
        return reminder
    
    def suggest_balance_activities(self) -> List[str]:
        """Suggest activities to maintain work-life balance."""
        activities = [
            "🏃 Physical: 30-min walk, yoga, or workout",
            "🎨 Creative: Drawing, music, cooking, or crafting",
            "👥 Social: Coffee with friends, group study, or phone call",
            "🧘 Mindful: Meditation, journaling, or nature time",
            "😄 Fun: Movie, game, hobby, or something that makes you laugh",
            "💤 Rest: Quality sleep, power nap, or just doing nothing"
        ]
        
        print("\n⚖️ Activities for Balance:\n")
        for activity in activities:
            print(f"  {activity}")
        
        print("\n💡 Tip: Schedule at least one of these daily!")
        return activities
    
    # ==================== GOAL & PROGRESS TRACKING ====================
    
    def set_goal(self, goal: str, deadline: Optional[str] = None) -> Dict:
        """Set an academic or wellness goal."""
        goal_data = {
            "goal": goal,
            "created": datetime.now().isoformat(),
            "deadline": deadline,
            "status": "in_progress",
            "milestones": []
        }
        
        self.goals.append(goal_data)
        
        print(f"\n🎯 Goal Set: {goal}")
        if deadline:
            print(f"   Deadline: {deadline}")
        print("   Status: In Progress ✨\n")
        
        return goal_data
    
    def daily_focus_strategy(self) -> Dict:
        """Suggest daily focus strategy."""
        strategies = [
            {
                "name": "Pomodoro Technique",
                "description": "25 min focus + 5 min break",
                "best_for": "Sustained concentration"
            },
            {
                "name": "Time Blocking",
                "description": "Assign specific time slots to tasks",
                "best_for": "Managing multiple subjects"
            },
            {
                "name": "Eat the Frog",
                "description": "Do hardest task first",
                "best_for": "Avoiding procrastination"
            },
            {
                "name": "The 2-Minute Rule",
                "description": "If it takes <2 min, do it now",
                "best_for": "Clearing small tasks"
            }
        ]
        
        strategy = random.choice(strategies)
        
        print(f"\n⚡ Today's Focus Strategy: {strategy['name']}\n")
        print(f"   How: {strategy['description']}")
        print(f"   Best for: {strategy['best_for']}\n")
        
        return strategy
    
    def express_concerns(self, concern: str) -> str:
        """Provide a safe space to express challenges."""
        print(f"\n💙 Thank you for sharing, {self.student_name}.\n")
        print("I hear you. What you're feeling is valid.")
        print("Academic pressure is real, and it's okay to struggle sometimes.\n")
        
        responses = [
            "Would it help to break this challenge into smaller, manageable steps?",
            "Have you been able to talk to anyone else about this?",
            "Sometimes just acknowledging the difficulty is the first step forward.",
            "Remember: asking for help is a sign of strength, not weakness."
        ]
        
        response = random.choice(responses)
        print(f"💭 {response}\n")
        
        return response
    
    # ==================== SUMMARY & REPORTS ====================
    
    def get_summary(self) -> str:
        """Get a summary of activity and recommendations."""
        summary = f"""
╔════════════════════════════════════════════════════════════╗
║          GOOD AGENT - STUDENT SUMMARY                      ║
╚════════════════════════════════════════════════════════════╝

👤 Student: {self.student_name}
📚 Field: {self.field_of_study}
📅 Date: {datetime.now().strftime("%Y-%m-%d")}

📖 ACADEMIC PROGRESS
   • Papers in reading list: {len(self.reading_list)}
   • Study sessions logged: {len(self.study_sessions)}
   • Active goals: {len([g for g in self.goals if g['status'] == 'in_progress'])}

🌱 WELLNESS CHECK
   • Check-ins completed: {len(self.wellness_checkins)}
   • Last check-in: {self.wellness_checkins[-1]['timestamp'][:10] if self.wellness_checkins else 'None'}

💡 REMINDER
   Balance is key! You're making progress. Keep going! 🌟

╚════════════════════════════════════════════════════════════╝
        """
        print(summary)
        return summary


# ==================== EXAMPLE USAGE ====================

def main():
    """Demonstrate the Good Agent features."""
    
    print("=" * 60)
    print("    🌟 GOOD AGENT - Academic & Wellness Companion 🌟")
    print("=" * 60)
    
    # Initialize agent
    agent = GoodAgent("Alex", "Computer Science")
    
    # Academic features
    agent.recommend_papers("Machine Learning", count=3)
    agent.suggest_journals()
    
    topics = ["Neural Networks", "Deep Learning", "NLP", "Computer Vision"]
    agent.create_study_schedule(topics, days=5)
    
    agent.break_down_topic("Machine Learning")
    
    # Wellness features
    agent.wellness_checkin()
    agent.suggest_coping_strategies("medium")
    agent.motivational_reminder()
    agent.suggest_balance_activities()
    
    # Goal setting
    agent.set_goal("Complete ML course by end of month", "2025-01-31")
    agent.daily_focus_strategy()
    
    # Express concerns
    agent.express_concerns("Feeling overwhelmed with upcoming exams")
    
    # Summary
    agent.get_summary()


if __name__ == "__main__":
    main()