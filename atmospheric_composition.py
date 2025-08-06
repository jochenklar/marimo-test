import marimo

__generated_with = "0.14.16"
app = marimo.App(width="medium")


@app.cell
def _():
    import urllib.request
    from pathlib import Path

    import pandas as pd
    import altair as alt

    data_path = Path('data')
    return alt, data_path, pd, urllib


@app.cell
def _(data_path, urllib):
    for url in [
        'https://files.isimip.org/ISIMIP3a/InputData/climate/atmosphere_composition/co2/obsclim/co2_obsclim_annual_1850_2021.txt',
        'https://files.isimip.org/ISIMIP3b/InputData/climate/atmosphere_composition/co2/picontrol/co2_picontrol_annual_1850_2014.txt',
        'https://files.isimip.org/ISIMIP3b/InputData/climate/atmosphere_composition/co2/historical/co2_historical_annual_1850_2014.txt',
        'https://files.isimip.org/ISIMIP3b/InputData/climate/atmosphere_composition/co2/ssp126/co2_ssp126_annual_2015_2100.txt',
        'https://files.isimip.org/ISIMIP3b/InputData/climate/atmosphere_composition/co2/ssp370/co2_ssp370_annual_2015_2100.txt',
        'https://files.isimip.org/ISIMIP3b/InputData/climate/atmosphere_composition/co2/ssp585/co2_ssp585_annual_2015_2100.txt'
        ]:
            file_path = data_path / url.split('/')[-1]
            if not file_path.exists():
                file_path.parent.mkdir(exist_ok=True)
                urllib.request.urlretrieve(url, file_path)
    return


@app.cell
def _(data_path, pd):
    obsclim_path = data_path / "co2_obsclim_annual_1850_2021.txt"
    obsclim_df = pd.read_csv(
        obsclim_path,
        sep=r'\s+',
        header=None,
        names=["year", "concentration"],
        parse_dates=["year"]
    )
    obsclim_df
    return obsclim_df, obsclim_path


@app.cell
def _(alt, obsclim_df, obsclim_path):
    obsclim_chart = alt.Chart(obsclim_df).mark_line(point=True).encode(
        x=alt.X("year:T", title="Year"),
        y=alt.Y("concentration:Q", title="Concentration", scale=alt.Scale(domain=[250, 500])),
        tooltip=['year', 'concentration']
    ).add_params(
        alt.selection_interval(bind='scales', name='zoom')
    ).properties(
        title=obsclim_path.stem,
        width=400,
        height=400
    )
    obsclim_chart
    return


@app.cell
def _(alt, data_path, pd):
    _paths = [
        data_path / "co2_ssp126_annual_2015_2100.txt",
        data_path / "co2_ssp370_annual_2015_2100.txt",
        data_path / "co2_ssp585_annual_2015_2100.txt",
    ]

    _charts = []
    for _path in _paths:
        _df = pd.read_csv(_path, sep=r'\s+', header=None, names=["year", "concentration"], parse_dates=["year"])
        _chart = (alt.Chart(_df).mark_line(point=True).encode(
            x=alt.X("year:T", title="Year"),
            y=alt.Y("concentration:Q", title="Concentration")
        ).properties(
            title=_path.stem,
            width=250,
            height=250
        ))
        _charts.append(_chart)

    future_chart = alt.hconcat(*_charts).resolve_scale(x='shared', y='shared')
    future_chart
    return (future_chart,)


@app.cell
def _(alt, data_path, pd):
    _paths = [
        data_path / "co2_historical_annual_1850_2014.txt",
        data_path / "co2_obsclim_annual_1850_2021.txt",
        data_path / "co2_picontrol_annual_1850_2014.txt",
    ]

    _charts = []
    for _path in _paths:
        _df = pd.read_csv(_path, sep=r'\s+', header=None, names=["year", "concentration"], parse_dates=["year"])
        _chart = (alt.Chart(_df).mark_line(point=True).encode(
            x=alt.X("year:T", title="Year"),
            y=alt.Y("concentration:Q", title="Concentration")
        ).properties(
            title=_path.stem,
            width=250,
            height=250
        ))
        _charts.append(_chart)

    historical_chart = alt.hconcat(*_charts).resolve_scale(x='shared', y='shared')
    historical_chart
    return (historical_chart,)


@app.cell(hide_code=True)
def _(alt, future_chart, historical_chart):
    alt.vconcat(historical_chart, future_chart).resolve_scale(x='shared', y='shared').add_params(
        alt.selection_interval(bind='scales', name='zoom')
    )
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
