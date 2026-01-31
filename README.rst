####################
modCAM documentation
####################

ModCAM documentation follows the `Diátaxis`_ principles. This repository contains the `Tutorials`_, `How-To Guides`_, and `Explanations`_, while the modCAM projects (the `core C++ library`_ and the bindings) contain their respective `Reference`_ documents.

.. _Diátaxis: https://diataxis.fr/

.. _Tutorials: https://diataxis.fr/tutorials/

.. _How-To Guides: https://diataxis.fr/how-to-guides/

.. _Explanations: https://diataxis.fr/explanation/

.. _core C++ library: https://github.com/modCAM/modcam

.. _Reference: https://diataxis.fr/reference/

****************
Suggest a change
****************

If you want to suggest a change, please start by opening an `issue`_ to raise awareness. However, before opening an issue, please search existing issues to see if your idea has already been suggested. If it has, add a comment to the existing issue instead of opening a new one.

If you want to work on the improvements yourself, thank you! You can fork the repository, make your changes, and open a `pull request`_.

.. _issue: https://github.com/modCAM/modcam/issues

.. _pull request: https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request-from-a-fork

*******************************
Build the documentation locally
*******************************

The modCAM documentation is automatically built and published by `Read the Docs`_. If you want to build the documentation locally, you'll use `Sphinx`_. The necessary Python packages are in ``requirements.txt``.

To build the docs, first set up a Python virtual environment::

	python -m venv .venv             # Create a Python virtual environment
	source .venv/bin/activate        # Activate the environment
	pip install -r requirements.txt  # Install the necessary Python packages

Then, build with Sphinx::

	sphinx-build -b html docs/ build/docs/sphinx

.. _Read the Docs: https://docs.readthedocs.com/platform/stable/index.html#

.. _Sphinx: https://www.sphinx-doc.org/en/master/index.html
