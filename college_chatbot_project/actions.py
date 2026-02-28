from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet
import json

with open("data/colleges.json", "r", encoding="utf-8") as f:
    COLLEGES = json.load(f)["colleges"]

class ActionListColleges(Action):
    def name(self):
        return "action_list_colleges"

    def run(self, dispatcher, tracker, domain):
        text = "Available Colleges:\n"
        for c in COLLEGES.keys():
            text += f"- {c}\n"
        dispatcher.utter_message(text=text)
        return []

class ActionSetCollege(Action):
    def name(self):
        return "action_set_college"

    def run(self, dispatcher, tracker, domain):
        college = next(tracker.get_latest_entity_values("college_name"), None)

        if college in COLLEGES:
            dispatcher.utter_message(text=f"You selected {college}")
            return [SlotSet("college_name", college)]

        dispatcher.utter_message(text="College not found. Please choose from the list.")
        return []

class ActionGetCourses(Action):
    def name(self):
        return "action_get_courses"

    def run(self, dispatcher, tracker, domain):
        college = tracker.get_slot("college_name")
        if college:
            courses = "\n".join(COLLEGES[college]["courses"])
            dispatcher.utter_message(text=f"Courses offered:\n{courses}")
        else:
            dispatcher.utter_message(text="Please select a college first.")
        return []

class ActionGetFees(Action):
    def name(self):
        return "action_get_fees"

    def run(self, dispatcher, tracker, domain):
        college = tracker.get_slot("college_name")
        if college:
            dispatcher.utter_message(text=f"Fees: {COLLEGES[college]['fees']}")
        else:
            dispatcher.utter_message(text="Please select a college first.")
        return []

class ActionGetPlacement(Action):
    def name(self):
        return "action_get_placement"

    def run(self, dispatcher, tracker, domain):
        college = tracker.get_slot("college_name")
        if college:
            dispatcher.utter_message(text=f"Placement: {COLLEGES[college]['placement']}")
        return []

class ActionGetAdmission(Action):
    def name(self):
        return "action_get_admission"

    def run(self, dispatcher, tracker, domain):
        college = tracker.get_slot("college_name")
        if college:
            dispatcher.utter_message(text=f"Admission: {COLLEGES[college]['admission']}")
        return []

class ActionGetLocationContact(Action):
    def name(self):
        return "action_get_location_contact"

    def run(self, dispatcher, tracker, domain):
        college = tracker.get_slot("college_name")
        if college:
            dispatcher.utter_message(text=f"Contact: {COLLEGES[college]['contact']}")
        return []

class ActionGetCourseDetails(Action):
    def name(self):
        return "action_get_course_details"

    def run(self, dispatcher, tracker, domain):
        course = next(tracker.get_latest_entity_values("course_name"), None)
        college = tracker.get_slot("college_name")

        if college and course:
            dispatcher.utter_message(text=f"{course} details at {college}.")
        else:
            dispatcher.utter_message(text="Please specify course and college.")
        return []

class ActionDefaultFallback(Action):
    def name(self):
        return "action_default_fallback"

    def run(self, dispatcher, tracker, domain):
        dispatcher.utter_message(text="Sorry, I didn't understand. Please try again.")
        return []
