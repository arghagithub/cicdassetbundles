import dlt

@dlt.table(
    name="demo"
)
def demo():
  return spark.range(10)


@dlt.table(
    name="depend_demo"
)

def depend_demo():
    return spark.read.table("demo")