# Returning a program for another batch

[Overview](../README.md) · [Starting result](parallel_program.md) · [Finite check](../verification/check_return_program.py)

Keep the [flat-rank program](model.md) on d levels with 1 ≤ r < d, k simultaneous targets and unhalved diamond error 0 < ε ≤ 1/8. Require the output channel on the data to approximate the ideal reflected batch **tensored with the entire original product of N program states**, independent of the data and their external reference. The processor may alter the programs. Only their final joint state matters. The matching upper bound even preserves an inaccessible purification of the supplied programs.

The necessary count is Ω(r k²/ε²) and O(r k(r+k)/ε²) suffice. These match for k ≥ r. Individual marginal accuracy would not justify the reuse argument below.

## Save each output specimen

Use N distinct collision partners, retaining each after use, and the exact collective [swap sum](parallel_program.md) H with mean G on the data. Put h = πr/N. For purified program vector v let B be the data matrix element of exp(−ihH) between v and itself. It is a contraction. The amplitude estimate is

    ‖B − exp(−ihG)‖ ≤ h² ‖E(H²)−G²‖ / 2.

Indeed, project onto the initial program ray with the identity on the data. Starting inside it, the norm leaking into its complement by time t is at most t times the off-diagonal block norm, by variation of constants in the complement. Solving the projected equation then gives the bound by integrating this leakage times the same norm. Its square is the variance norm by block multiplication.

Projecting all fresh purifications back onto their original rays gives the amplitude B^N. Telescoping contractions and the [variance evaluation](parallel_program.md) bound its distance from the ideal unitary by N h² (k+k(k−1)/r)/2. Therefore for every purified data input the real overlap with the target joint vector is at least one minus that amount. The vector distance is at most the square root of twice the deficit, and the unhalved trace distance is at most twice the vector distance. This proves the upper order. No projections are performed. They only evaluate coherence with the original programs. Known interactions can be synthesized to total operator error ε/4 by allocating ε/(4N) per collision with the ideal estimate set to ε/2. Every output specimen must now be retained.

## Spend the same specimens repeatedly

Apply the processor m = floor(1/(4ε)) times with the very same returned program registers, inserting the known reference reflection of the [pair-discrimination proof](converse.md) after each batch. Telescope with an ideal prefix. At each replacement the incoming programs are fresh in state and independent of the data in that prefix, so the joint contract applies. The accumulated trace-norm error is at most mε. No guarantee about a processor on arbitrary corrupted programs is needed.

Rotate just one of r support directions by θ = π/(4km) into an unused dimension. The ideal repeated outputs on the two-direction superposition are orthogonal. Thus the two original program products must have trace distance bounded below by a positive constant. Their root fidelity is (1−(1−cos θ)/r)^N by the principal angles. The fidelity bound on distinguishability forces N = Ω(r/θ²), as claimed. With consumed programs the same argument would have charged mN input specimens.
