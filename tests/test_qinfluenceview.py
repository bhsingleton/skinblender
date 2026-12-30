import unittest

from dcc.vendor.Qt import QtGui, QtWidgets
from skinblender.ui.views.qinfluenceview import QInfluenceView


class TestInfluenceView(unittest.TestCase):

    def test_selected_rows_are_independent(self):
        """Excluding the precision target must not change the view's selection."""

        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        view = QInfluenceView()
        view.setSelectionMode(QtWidgets.QAbstractItemView.ExtendedSelection)
        view.setModel(QtGui.QStandardItemModel(3, 2, view))
        view.selectRows([0, 2])

        sources = view.selectedRows()
        sources.remove(0)

        self.assertCountEqual(view.selectedRows(), [0, 2])
        self.assertCountEqual([index.row() for index in view.selectionModel().selectedRows()], [0, 2])
