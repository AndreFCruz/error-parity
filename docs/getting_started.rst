Getting started
===============

The :code:`error-parity` package provides fast postprocessing of any
score-based predictor to meet error-rate fairness criteria, mapping out
accuracy–fairness trade-offs.

Quick start
-----------

.. code-block:: python

   from error_parity import RelaxedThresholdOptimizer

   # Given any trained model that outputs real-valued scores
   fair_clf = RelaxedThresholdOptimizer(
       predictor=lambda X: model.predict_proba(X)[:, -1],  # sklearn-style
       constraint="equalized_odds",                        # others available
       tolerance=0.05,                                     # fairness tolerance
   )

   # Fit the fairness adjustment on data (X, y) with sensitive group labels
   fair_clf.fit(X=X, y=y, group=group)

   # Use as a classifier (group information is required for fair predictions)
   y_pred = fair_clf(X=X_test, group=group_test)

What next?
----------

- See the :doc:`installation` page for setup options.
- Explore the :doc:`notebooks` for end-to-end examples.
- Browse the :doc:`modules` for the full API reference.
- Read :doc:`fairness_constraints` to understand supported criteria.

Notes on upstream
-----------------

This package is a maintained fork of
`socialfoundations/error-parity <https://github.com/socialfoundations/error-parity>`_.
Interfaces and behavior track the upstream repository closely.
