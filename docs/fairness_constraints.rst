Fairness constraints
====================

The optimizer supports several group fairness criteria using error rates. Let
\(\mathcal{S}\) denote the set of sensitive groups and \(r\ge 0\) a tolerance.

Equalized odds (default)
------------------------

Ensures parity of both true positive rate (TPR) and false positive rate (FPR)
across groups. With the \(\ell_p\) distance between group ROC points:

\[ \max_{a,b\in\mathcal{S}} \lVert ROC_a - ROC_b \rVert_p \le r. \]

- Configure with ``constraint="equalized_odds"``.
- Choose ``l_p_norm`` to select the relaxation:
  - ``np.inf`` (default): max difference over TPR and FPR.
  - ``1``: sum of absolute differences in TPR and FPR (twice the average absolute odds).

Equal opportunity
-----------------

Parity on TPR only:

\[ \max_{a,b\in\mathcal{S}} \Big(\Pr[\hat Y=1\mid S=a, Y=1]-\Pr[\hat Y=1\mid S=b, Y=1]\Big) \le r. \]

- Configure with ``constraint="true_positive_rate_parity"``.

Predictive equality
-------------------

Parity on FPR only:

\[ \max_{a,b\in\mathcal{S}} \Big(\Pr[\hat Y=1\mid S=a, Y=0]-\Pr[\hat Y=1\mid S=b, Y=0]\Big) \le r. \]

- Configure with ``constraint="false_positive_rate_parity"``.

Demographic parity
------------------

Parity on predicted positive rate:

\[ \max_{a,b\in\mathcal{S}} \Big(\Pr[\hat Y=1\mid S=a]-\Pr[\hat Y=1\mid S=b]\Big) \le r. \]

- Configure with ``constraint="demographic_parity"``.

Usage
-----

Select a constraint and tolerance when creating
``error_parity.RelaxedThresholdOptimizer``. Example:

.. code-block:: python

   from error_parity import RelaxedThresholdOptimizer

   fair_clf = RelaxedThresholdOptimizer(
       predictor=predict_scores,
       constraint="equalized_odds",
       tolerance=0.05,
       l_p_norm=float("inf"),
   )

   fair_clf.fit(X, y, group)

   y_pred = fair_clf(X_test, group_test)

Notes
-----

- The optimization uses CVXPY to solve for the optimal fair operating points on
  group ROC convex hulls.
- When a group's ROC operating point lies in the interior of a segment,
  randomized decisions may be introduced to match the optimal solution.
- See the :doc:`notebooks` for detailed end-to-end examples.