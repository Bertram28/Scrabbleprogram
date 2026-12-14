import wx
import gui

class ScrabbleFrame(gui.MF):
	def __init__(self,parent):
		gui.MF.__init__(self,parent)

	def close_func( self, event ):
		self.Close()
	
	def check_ordet(self, event):
			resultat = "Ordet findes ikke"
		ord = self.resultat_static.GetValue(resultat)
		return super().check_ordet(event)

	def skift_spille(self,Event)
		dlg = gui.SpilleDialog(self)
	resultat = dlg.ShowModal()
	if resultat == wx.ID_OK:	
		spiller = dlg.spiller_chose.Getseletion()
		self.spile_staticText.SetLabelText(str(spille))
	return super().skift_spiller(event)


		            
	

	
		
app = wx.App(False)
frame = ScrabbleFrame(None)
frame.Show(True)
app.MainLoop()