import streamlit as st

st.set_page_config(page_title="Black Hole Quiz", page_icon="🕳️")

# session_state remembers values between clicks (Streamlit reruns the
# whole script every time you click a button, so we need this to
# remember what stage/name/score we're at)
if 'stage' not in st.session_state:
    st.session_state.stage = 'intro'
if 'name' not in st.session_state:
    st.session_state.name = ''
if 'signal' not in st.session_state:
    st.session_state.signal = 87

st.title("🕳️ WELCOME TO THE BLACK HOLE QUIZ!")

# ---------------- INTRO ----------------
if st.session_state.stage == 'intro':
    name_input = st.text_input("What is your name?")
    if st.button("Start Quiz") and name_input:
        st.session_state.name = name_input
        st.session_state.stage = 'q1'
        st.rerun()

# ---------------- QUESTION 1 ----------------
elif st.session_state.stage == 'q1':
    if 'q1_answered' not in st.session_state:
        st.session_state.q1_answered = False

    st.write(f"Hello {st.session_state.name}! Let's see how much you know about black holes.")
    st.subheader("1. Can light escape a black hole?")
    ans = st.radio("Your answer:", ["A) Yes", "B) No"], index=None, disabled=st.session_state.q1_answered)

    if not st.session_state.q1_answered:
        if st.button("Submit Answer", key="q1submit") and ans is not None:
            st.session_state.q1_answered = True
            st.session_state.q1_correct = (ans == "B) No")
            st.rerun()
    else:
        if st.session_state.q1_correct:
            st.success("Correct, good job!")
        else:
            st.error("Incorrect, you are almost there!")
        st.info("Once light crosses the event horizon, it cannot escape. "
                 "Gravity there is so extreme that all paths for light bend "
                 "inward toward the center, making escape impossible.")
        if st.button("Next Question ➡️", key="q1next"):
            st.session_state.stage = 'q2'
            st.rerun()

# ---------------- QUESTION 2 ----------------
elif st.session_state.stage == 'q2':
    if 'q2_answered' not in st.session_state:
        st.session_state.q2_answered = False

    st.subheader("2. A body weighs 2.56 kg. What is its energy (×10⁸ J)?")
    st.write("Options:", [23.04, 32.05, 23.05, 22.05, 11.05])
    ans = st.text_input("Your answer:", disabled=st.session_state.q2_answered)

    if not st.session_state.q2_answered:
        if st.button("Submit Answer", key="q2submit"):
            st.session_state.q2_correct = (ans.strip() == "23.04")
            if st.session_state.q2_correct:
                st.session_state.q2_answered = True
                st.rerun()
            else:
                st.error("Incorrect. Hint: use Einstein's formula E = mc²")
    else:
        st.success("Wow correct, we have Einstein here!!")
        if st.button("Next Question ➡️", key="q2next"):
            st.session_state.stage = 'q3'
            st.rerun()

# ---------------- QUESTION 3 ----------------
elif st.session_state.stage == 'q3':
    st.subheader("MISSION 3: CORE BREACH")
    st.write("An unmanned probe has reached the centre of a black hole. "
              "Mission Control needs YOUR help.")
    st.write("3. Which part of a black hole lies at its very centre?")
    ans = st.radio("Your answer:",
                    ["A) Event Horizon", "B) Singularity", "C) Accretion Disk", "D) Photon Sphere"],
                    index=None)
    locked = st.checkbox("Lock my answer")
    if locked and ans is not None:
        if ans == "B) Singularity":
            st.success("Correct! The singularity lies at the very centre of a black hole.")
        else:
            st.error("Not quite — the singularity is the point at the very centre.")
        if st.button("Next Question ➡️", key="q3next"):
            st.session_state.stage = 'q4'
            st.rerun()

# ---------------- QUESTION 4 ----------------
elif st.session_state.stage == 'q4':
    st.subheader("MISSION 4: SIGNAL INTEGRITY")
    st.progress(st.session_state.signal / 100)
    st.write(f"Signal integrity: {st.session_state.signal}%")
    st.write("4. As the probe nears the event horizon, how does ITS clock look "
              "to YOU, watching safely from Earth?")
    ans = st.radio("Transmit your answer:",
                    ["A) Speeding up", "B) Slowing down, almost freezing",
                     "C) Unchanged", "D) Running backward"], index=None)
    if st.button("Transmit", key="q4submit"):
        if ans == "B) Slowing down, almost freezing":
            st.success("SIGNAL STABILIZED. Correct! This is gravitational time dilation — "
                        "the deeper something falls into a black hole's gravity, the slower "
                        "its time appears to run to a distant observer.")
            st.session_state.stage = 'done'
            st.rerun()
        elif ans is not None:
            st.session_state.signal -= 20
            if st.session_state.signal <= 0:
                st.error("SIGNAL LOST. The answer was B — gravitational time dilation.")
                st.session_state.stage = 'done'
                st.rerun()
            else:
                st.warning(f"WRONG SIGNAL. Integrity dropping... now at {st.session_state.signal}%")

# ---------------- DONE ----------------
elif st.session_state.stage == 'done':
    st.balloons()
    st.header(f"Thanks for playing, {st.session_state.name}! 🚀")
    if st.button("Play Again"):
        st.session_state.stage = 'intro'
        st.session_state.signal = 87
        st.rerun()
