# Biased phase histories in a thermal bath

At half-entropy energy resolution, the optimal adaptive simulation error for biased phase flips equals the largest one-sided gap between the bath and history information distributions, up to vanishing error.

## Returning each qubit before seeing the next

A pure environment with D states supplies at most D independent history directions. A mixed thermal bath can contribute an initial label and a final label. Energy conservation limits which pairs of labels can occur. Here the bath has independently sampled uniform gaps on [1,2] and fixed positive finite inverse temperature. Its allowed commutator norm per gate is 2^(−H/2), where H is its realized entropy in bits. The simulator has a preassigned gate per call, a closed bath and no other persistent memory.

### A block with two labels

For a two-dimensional uniform energy block, assign the classical error strings 00 and 11 to the first two calls in the computational basis. For the next two calls assign 01 and 10 in the Hadamard basis. On each visit apply the indicated phase flip under control of the appropriate bath basis vector. The bath is never measured. Conditional on the initial index, each final index has weight one half when the bath is traced out. Thus the histories 0001, 0010, 1101 and 1110 each have weight one quarter, including for an adaptive user. What matters is that the second basis is unbiased relative to the first and remains fixed throughout the second half.

### From the example to biased errors

The two lists need not contain distinct strings or even the same number of distinct strings. Assign a pair of Hamming weights to each thermal block. Within each half sample the list uniformly from the indicated weight class at design time. A single block need not reproduce either half well. The total error follows from independent list choices across many blocks and a bound on the sum of their squared masses.

At error probability one quarter, the target history information fluctuates along with the bath information. Testing all rank thresholds and coupling the two distributions gives the one-sided difference of cumulative probabilities. The controlling count prices near-energy label pairs. This comparison concerns a mixed, disordered bath with a fixed schedule. It does not change the pure-bath theorem with a repeated identical gate.

## Proof and checks

The [full derivation in Thermal-Dephasing-Resolution](https://github.com/GoGoKo699/Thermal-Dephasing-Resolution/blob/ee6f9ce3f1dc78c0e4798b9266d9203c0c449310/science/biased-histories.md) gives the hypotheses, proof and limits. The [original account](https://github.com/GoGoKo699/Quantum-Bath-Reliability/tree/3ca892fce304c011f7a3ff66ae286e36155f8489/science) supplies the starting model here.

Run `python3 verification/check_biased_histories.py` from the repository root to [check the finite example](../verification/check_biased_histories.py). See the [guided application](../learning/MILESTONES.md) and [overview](../README.md).
