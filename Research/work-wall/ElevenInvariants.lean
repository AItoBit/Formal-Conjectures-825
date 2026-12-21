/- Independent finite checks for the examples in google-deepmind/formal-conjectures
   PRs 10203 (Gausz) and 10437 (Flowers et al.). Lean 4.34.1. -/
namespace Eleven
abbrev Graph := List (List Nat)
def vs := List.range 11
def nb (g : Graph) (v : Nat) := g[v]?.getD []
def subsets : List Nat → List (List Nat)
  | [] => [[]]
  | x :: xs => let ss := subsets xs; ss ++ ss.map (x :: ·)
def simple (g : Graph) := vs.all fun i =>
  !(nb g i).contains i && vs.all fun j => (nb g i).contains j == (nb g j).contains i
def reach (g : Graph) : Nat → List Nat
  | 0 => [0]
  | n+1 => let r := reach g n; vs.filter fun v =>
      r.contains v || (nb g v).any r.contains
def gamma (g : Graph) :=
  ((subsets vs).filter fun s => vs.all fun v =>
    s.contains v || ((nb g v).filter s.contains).length >= 2).foldl
      (fun m s => min m s.length) 12
def insertDeg (d : Nat) : List Nat → List Nat
  | [] => [d]
  | x :: xs => if d ≤ x then d :: x :: xs else x :: insertDeg d xs
def degrees (g : Graph) := (vs.map fun i => (nb g i).length).foldr insertDeg []
def bound389 (g : Graph) :=
  let ds := degrees g
  let m := ds.foldl (fun k d => max k (ds.count d)) 0
  m * (ds[11/4-1]?.getD 0 + (ds.filter (· ≤ 2)).length) - 1
def wp (g : Graph) :=
  let ds := degrees g
  ((List.range 12).filter fun k => k + ds[k-1]?.getD 0 ≤ 11).foldl max 0
def localAlpha (g : Graph) (v : Nat) :=
  ((subsets (nb g v)).filter fun s =>
    s.all fun i => !(nb g i).any s.contains).foldl (fun k s => max k s.length) 0
def multiplicity (g : Graph) :=
  let ls := vs.map (localAlpha g)
  ls.count (ls.foldl min 12)
-- J??FFfwt{__
def g389 : Graph := [[6, 7, 8, 9, 10], [6, 7, 8, 9], [6, 7, 8], [7, 8, 9, 10], [8], [9], [0, 1, 2, 7, 9], [0, 1, 2, 3, 6, 9], [0, 1, 2, 3, 4, 9], [0, 1, 3, 5, 6, 7, 8, 10], [0, 3, 9]]
-- JoZfnjtrwC?
def g399 : Graph := [[1, 2, 5, 6, 7, 8, 9], [0, 4, 5, 6, 7, 8, 9], [0, 4, 5, 6, 7, 8], [6, 7, 8], [1, 2, 9], [0, 1, 2, 6, 7, 8, 9], [0, 1, 2, 3, 5, 9, 10], [0, 1, 2, 3, 5, 8, 9], [0, 1, 2, 3, 5, 7, 9], [0, 1, 4, 5, 6, 7, 8], [6]]
set_option maxHeartbeats 0
set_option maxRecDepth 20000
theorem check389 : simple g389 = true ∧ reach g389 10 = vs ∧
    gamma g389 = 6 ∧ bound389 g389 = 5 ∧ gamma g389 > bound389 g389 := by
  decide +kernel
theorem check399 : simple g399 = true ∧ reach g399 10 = vs ∧
    gamma g399 = 5 ∧ wp g399 = 4 ∧ multiplicity g399 = 1 ∧
    3 * gamma g399 > 2 * wp g399 + 6 * multiplicity g399 := by
  decide +kernel
#print axioms check389
#print axioms check399
end Eleven
