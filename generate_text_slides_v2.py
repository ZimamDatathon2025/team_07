import matplotlib.pyplot as plt
import textwrap

def create_text_slide_v2(title, bullet_points, filename, figsize=(12, 7)):
    """Creates a beautiful, minimalist text slide with proper bullet points."""
    fig, ax = plt.subplots(figsize=figsize)
    fig.patch.set_facecolor('#f0f3f7')
    ax.axis('off')

    # Title
    ax.text(0.05, 0.9, title, fontsize=32, fontweight='bold', color='#40466e', va='top')
    
    # Body Text (line by line)
    v_offset = 0.75
    for point in bullet_points:
        # Wrap each bullet point individually
        wrapped_lines = textwrap.wrap(point, width=75)
        
        # Display the first line with a bullet
        ax.text(0.05, v_offset, f"•  {wrapped_lines[0]}", fontsize=18, color='#333333', va='top', ha='left')
        v_offset -= 0.07 # Line spacing
        
        # Display subsequent wrapped lines without a bullet, indented
        for line in wrapped_lines[1:]:
            ax.text(0.08, v_offset, line, fontsize=18, color='#333333', va='top', ha='left')
            v_offset -= 0.07

        v_offset -= 0.03 # Extra space between bullet points
    
    plt.tight_layout(pad=2.0)
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    plt.close()

# --- Slide 1: Definitions ---
title1 = "Key Definitions"
points1 = [
    "Suspicion of Infection: This clinical event is defined as the first administration of an antibiotic that occurs within 24 hours AFTER a blood culture was drawn.",
    "Time to Suspicion (The Delay): This is our primary outcome. It measures the time, in hours, from the moment of hospital admission to the 'Suspicion of Infection' event."
]
create_text_slide_v2(title1, points1, "slide_definitions.png")
print("1. Corrected Definitions slide saved.")

# --- Slide 2: Methods ---
title2 = "Methodology at a Glance"
points2 = [
    "Data Source: MIMIC-IV v3.1 - A large, real-world database of hospital admissions.",
    "Beta-Blocker Group: Patients who received a beta-blocker prescription at any time BEFORE the 'Suspicion of Infection' event.",
    "No Beta-Blocker Group: All other patients in the cohort."
]
create_text_slide_v2(title2, points2, "slide_methods.png")
print("2. Corrected Methods slide saved.")

# --- Slide 3: Assumptions ---
title3 = "Assumptions & Limitations"
points3 = [
    "Correlation, Not Causation: This is an observational study. It shows a strong association, but does not prove that beta-blockers directly cause the delay.",
    "Proxy for Sepsis Onset: The 'Suspicion of Infection' event is a robust clinical proxy, not a direct measurement of the exact moment of sepsis onset.",
    "Confounding Factors: Patients on beta-blockers were older and had more pre-existing conditions. Our analysis reports this but does not adjust for these differences."
]
create_text_slide_v2(title3, points3, "slide_assumptions.png")
print("3. Corrected Assumptions slide saved.")

# --- Slide 4: Conclusion ---
title4 = "Conclusion: The 'Clinical Masking' Hypothesis"
points4 = [
    "The significant delay in sepsis suspicion, which is associated with higher mortality, strongly suggests that beta-blockers may mask the early warning signs of sepsis (e.g., high heart rate).",
    "This can give a misleading impression of stability, leading to delayed diagnosis and treatment. Clinicians should therefore maintain a higher index of suspicion for sepsis in patients taking beta-blockers, even if their vital signs appear stable."
]
create_text_slide_v2(title4, points4, "slide_conclusion.png")
print("4. Corrected Conclusion slide saved.")
