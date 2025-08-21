.. error-parity documentation master file, created by
   sphinx-quickstart on Thu Nov 23 16:53:42 2023.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

Welcome to error-parity's documentation!
========================================

The :code:`error-parity` package enables fast postprocessing of any
score-based predictor to achieve error-rate fairness across societal groups,
mapping out attainable accuracy–fairness trade-offs.

Note on upstream
----------------

This documentation tracks a maintained fork of the upstream repository at
`socialfoundations/error-parity <https://github.com/socialfoundations/error-parity>`_.
Functionality and APIs follow the upstream closely.

Full code available on the `GitHub repository`_, 
including various `jupyter notebook examples`_ .

Check out the following sub-pages:

.. toctree::
   :maxdepth: 1

   Readme file <readme>
   Installation <installation>
   Getting started <getting_started>
   Fairness constraints <fairness_constraints>
   Example notebooks <notebooks>
   API reference <modules>


Citing
------

The :code:`error-parity` package is the basis for the following `publication`_:

.. code-block:: bib

   @inproceedings{
   cruz2024unprocessing,
   title={Unprocessing Seven Years of Algorithmic Fairness},
   author={Andr{\'e} Cruz and Moritz Hardt},
   booktitle={The Twelfth International Conference on Learning Representations},
   year={2024},
   url={https://openreview.net/forum?id=jr03SfWsBS}
   }

All additional supplementary materials are available on the `supp-materials`_ branch of the `GitHub repository`_.


Indices
=======

* :ref:`genindex`
* :ref:`modindex`


.. _GitHub repository: https://github.com/socialfoundations/error-parity
.. _jupyter notebook examples: https://github.com/socialfoundations/error-parity/tree/main/examples
.. _publication: https://arxiv.org/abs/2306.07261
.. _supp-materials: https://github.com/socialfoundations/error-parity/tree/supp-materials
