from manim import *
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.gtts import GTTSService

class NewtonsLawsOfMotion(VoiceoverScene):
    def construct(self):
        self.set_speech_service(GTTSService(lang="en"))
        self.camera.background_color = "#2d3c4c"

        # 1. The Hook (Approx. 4.5 seconds)
        hook_text = "Ever wondered why things move as they do, or why they stop? Newton's Laws of Motion are fundamental principles describing how objects interact and change their motion in our physical world."
        title = Text("Newton's Laws of Motion", font_size=48, color=YELLOW_A).to_edge(UP)
        with self.voiceover(text=hook_text) as tracker:
            self.play(Write(title), run_time=tracker.duration)
        self.wait(0.2)
        self.play(FadeOut(title))

        # 2. Foundational Concepts (Approx. 5.5 seconds)
        foundational_text = "These laws are built upon concepts like force, a push or pull; mass, an object's resistance to acceleration; and acceleration itself, the rate of change of velocity."
        
        force_text = Text("Force", font_size=36, color=BLUE).shift(2*LEFT)
        mass_text = Text("Mass", font_size=36, color=GREEN).next_to(force_text, RIGHT, buff=1)
        accel_text = Text("Acceleration", font_size=36, color=RED).next_to(mass_text, RIGHT, buff=1)
        
        concepts = VGroup(force_text, mass_text, accel_text)
        
        with self.voiceover(text=foundational_text) as tracker:
            self.play(Write(force_text), run_time=tracker.duration / 3)
            self.play(Write(mass_text), run_time=tracker.duration / 3)
            self.play(Write(accel_text), run_time=tracker.get_remaining_duration())
        self.wait(0.2)
        self.play(FadeOut(concepts))

        # 3. The Core Idea & Intuitive Explanation (Approx. 11 seconds)
        core_idea_text = "Newton's First Law states an object at rest stays at rest, and an object in motion stays in motion unless acted upon by an unbalanced force. The Second Law gives us the iconic formula: Force equals mass times acceleration, F equals m a."
        first_law_label = Text("1st Law: Inertia", font_size=32, color=BLUE_A).to_edge(UP)
        formula_f = MathTex("F", "= ", "m", "a").scale(1.8).shift(0.5*DOWN)
        
        with self.voiceover(text=core_idea_text) as tracker:
            self.play(Write(first_law_label), run_time=tracker.duration * 0.5)
            self.play(FadeOut(first_law_label), Write(formula_f), run_time=tracker.duration * 0.5)
        
        intuition_text = "This means a greater net force causes greater acceleration, while greater mass results in less acceleration for the same force. Finally, the Third Law: for every action, there is an equal and opposite reaction."
        third_law_label = Text("3rd Law: Action-Reaction", font_size=32, color=BLUE_A).to_edge(UP)
        
        with self.voiceover(text=intuition_text) as tracker:
            self.play(
                ApplyWave(formula_f[0]), # F
                run_time=tracker.duration * 0.3
            )
            self.play(
                ApplyWave(formula_f[2]), # m
                run_time=tracker.duration * 0.3
            )
            self.play(Transform(formula_f, third_law_label), run_time=tracker.get_remaining_duration())
        self.wait(0.2)
        self.play(FadeOut(third_law_label))
        
        # 4. A Key Example or Application (Approx. 4.5 seconds)
        example_text = "Think of a rocket launching. The engine expels hot gas downwards (action), and the gas pushes the rocket upwards (reaction), accelerating it into space, perfectly demonstrating F=ma."
        
        rocket = Triangle(fill_opacity=1, color=GREY_BROWN).rotate(PI/2).scale(0.8).shift(2*DOWN)
        flame = Polygon([-0.5, -0.5, 0], [0, -1.5, 0], [0.5, -0.5, 0], color=RED_ORANGE, fill_opacity=1).next_to(rocket, DOWN, buff=0)
        rocket_group = VGroup(rocket, flame)
        
        force_down = Arrow(ORIGIN, DOWN*1.5, color=RED).next_to(flame, DOWN, buff=0.1)
        force_up = Arrow(ORIGIN, UP*1.5, color=GREEN).next_to(rocket, UP, buff=0.1)
        
        with self.voiceover(text=example_text) as tracker:
            self.play(FadeIn(rocket_group), run_time=tracker.duration * 0.3)
            self.play(GrowArrow(force_down), run_time=tracker.duration * 0.3)
            self.play(GrowArrow(force_up), run_time=tracker.get_remaining_duration() * 0.4)
            self.play(rocket_group.animate.shift(3*UP), FadeOut(force_down, force_up), run_time=tracker.get_remaining_duration() * 0.6)
        self.play(FadeOut(rocket_group))
        
        # 5. The Summary (Approx. 2.5 seconds)
        summary_text = "These three laws are indispensable, forming the bedrock of classical mechanics and enabling countless technological advancements."
        final_title = Text("Understanding Motion", font_size=48, color=YELLOW_A)
        with self.voiceover(text=summary_text) as tracker:
            self.play(Write(final_title), run_time=tracker.duration)
        self.wait(0.5)
        self.play(FadeOut(final_title))