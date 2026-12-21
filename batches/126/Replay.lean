
/- Additional statement checks for batch 126. Append to the pinned source. -/
theorem Batch126.universal_fails :
    ¬ (type_of% @Arxiv.«1701.08900».second_moment) :=
  OMA.not_second_moment_general

#print axioms Batch126.universal_fails
#print axioms OMA.disproof
