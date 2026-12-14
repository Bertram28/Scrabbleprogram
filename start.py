Class ScrabbleFrame(gui.MainFrame)
    def check_ordet(self, event)
            resultat = "Ordet findes ikke!"
        self.resultat_staticText.SetLabel(resultat)
        return super().check_ordet(event)

    def skift_spiller(self, event):
        dlg = gui.SpillerDialog(self)
        resultat = dlg.ShowModal()
        if resultat == wx.ID_OK:
             spiller = dlg.spiller_choice.GetSelection()
             self.spiller_staticText.SetLabel(str(spiller))")
        return super().skift_spiller(event)

app = wx.App(False)
frame = ScrabbleFrame(None)
frame.Show(True)
app.MainLoop()