import concurrent.futures
import time

TIMEOUT = 3

SOURCES = {
    "Agent A": {
        "source": "Source A",
        "publisher": "Publisher A",
        "date": "2026-08-20",
        "claim": "The research subject has a HIGHER measured value.",
        "delay": 1.5,
    },
    "Agent B": {
        "source": "Source B",
        "publisher": "Publisher B",
        "date": "2026-08-22",
        "claim": "The research subject has a LOWER measured value.",
        "delay": 2.0,
    },
    "Agent C": {
        "source": "Source C",
        "publisher": "Publisher C",
        "date": "2026-08-24",
        "claim": "Source C provides additional context.",
        "delay": 5.0,
    },
}


def show_progress(agent, duration):
    steps = 20

    for i in range(steps + 1):
        percent = int(i * 100 / steps)
        bar = "█" * i + "░" * (steps - i)

        print(
            f"\r  {agent:<8} [{bar}] {percent:>3}%",
            end="",
            flush=True,
        )

        time.sleep(duration / steps)

    print()


def run_agent(agent):
    info = SOURCES[agent]

    show_progress(agent, info["delay"])

    return info


def main():
    print()
    print("=" * 70)
    print("          MULTI-AGENT RESEARCH — PRACTICAL DEMO")
    print("=" * 70)

    print()
    print("Research Question:")
    print("  What is the measured value of the research subject?")
    print()

    print("🚀 Starting 3 research agents IN PARALLEL...")
    print(f"⏱️ Timeout limit per agent: {TIMEOUT} seconds")
    print()

    start = time.time()

    results = {}
    completed = []
    timed_out = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:

        futures = {
            agent: executor.submit(run_agent, agent)
            for agent in SOURCES
        }

        for agent, future in futures.items():

            try:
                result = future.result(timeout=TIMEOUT)

                results[agent] = result
                completed.append(agent)

                print(f"  ✅ {agent} COMPLETED")
                print(f"     → {result['claim']}")
                print()

            except concurrent.futures.TimeoutError:

                timed_out.append(agent)

                print(f"  ⏱️ {agent} TIMED OUT")
                print(
                    f"     → Exceeded the {TIMEOUT}-second timeout limit."
                )
                print()

            except Exception as error:

                print(f"  ❌ {agent} FAILED: {error}")
                print()

    elapsed = time.time() - start

    print("-" * 70)
    print("                    RESEARCH COORDINATOR")
    print("-" * 70)

    print()
    print(f"  Agents started : 3")
    print(f"  Completed      : {len(completed)}")
    print(f"  Timed out      : {len(timed_out)}")
    print(f"  Execution time : {elapsed:.2f} seconds")
    print()

    if "Agent A" in results:
        print("📚 SOURCE A")
        print(f"   Publisher : {results['Agent A']['publisher']}")
        print(f"   Date      : {results['Agent A']['date']}")
        print(f"   Claim     : {results['Agent A']['claim']}")
        print()

    if "Agent B" in results:
        print("📚 SOURCE B")
        print(f"   Publisher : {results['Agent B']['publisher']}")
        print(f"   Date      : {results['Agent B']['date']}")
        print(f"   Claim     : {results['Agent B']['claim']}")
        print()

    if timed_out:
        print("⏱️ TIMEOUT RESULTS")

        for agent in timed_out:
            print(
                f"   ❌ {agent} exceeded the {TIMEOUT}-second limit."
            )

        print()

    print("-" * 70)
    print("                     CONFLICT DETECTION")
    print("-" * 70)

    print()

    if "Agent A" in results and "Agent B" in results:

        print("  ⚠️ CONFLICT DETECTED!")
        print()

        print("  Agent A says:")
        print("     HIGHER measured value")
        print()

        print("  Agent B says:")
        print("     LOWER measured value")
        print()

        print("  Both credible sources are PRESERVED.")
        print("  The system does not silently choose one.")

    else:

        print("  No conflict could be evaluated.")

    print()
    print("-" * 70)
    print("                       FINAL RESULT")
    print("-" * 70)

    print()
    print("  ✅ 3 agents launched concurrently")
    print("  ✅ Successful agent results preserved")
    print("  ✅ Source attribution preserved")
    print("  ✅ Publication dates preserved")
    print("  ✅ Conflicting claims preserved")
    print("  ✅ Timeout behavior demonstrated")
    print("  ✅ Partial results preserved")
    print()

    print("=" * 70)
    print("                 DEMONSTRATION COMPLETE")
    print("=" * 70)
    print()


if __name__ == "__main__":
    main()